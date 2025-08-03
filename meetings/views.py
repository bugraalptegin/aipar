# meetings/views.py

from django.shortcuts import render, get_object_or_404
from django.utils import timezone

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from agents.models import Agent
from chat.utils import query_openrouter       # chat app ichidagi utils.py
from memory_manager import MemoryManager      # root papkada memory_manager.py

from .models import Meeting, Transcript
from .serializers import (
    MeetingSerializer,
    VoteSerializer,
    TranscriptSerializer
)


class MeetingViewSet(viewsets.ModelViewSet):
    """
    API:
      GET    /api/meetings/                   → majlislar ro‘yxati
      POST   /api/meetings/                   → yangi majlis yaratish
      POST   /api/meetings/{pk}/vote/         → ovoz berish
      GET    /api/meetings/{pk}/transcripts/  → transcriptlar
      POST   /api/meetings/{pk}/chat/         → majlis doirasida chat
    """
    queryset = Meeting.objects.all().order_by('-date')
    serializer_class = MeetingSerializer

    @action(detail=True, methods=['post'])
    def vote(self, request, pk=None):
        meeting = self.get_object()
        serializer = VoteSerializer(data=request.data)
        if serializer.is_valid():
            vote = serializer.save(meeting=meeting)
            # permanent.json ga yozish
            mgr = MemoryManager(vote.agent)
            mgr.append_permanent({
                "type": "vote",
                "meeting": meeting.title,
                "agent": vote.agent.name,
                "choice": vote.choice,
            })
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['get'])
    def transcripts(self, request, pk=None):
        meeting = self.get_object()
        transcripts = meeting.transcripts.all()
        serializer = TranscriptSerializer(transcripts, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def chat(self, request, pk=None):
        """
        POST /api/meetings/{pk}/chat/
        Body:
        {
          "agent_id": <int> | "all",
          "messages": [
            {"role":"user","content":"..."},
            ...
          ]
        }
        """
        meeting = self.get_object()
        target = request.data.get("agent_id")
        messages = request.data.get("messages", [])

        # Basic validation
        if target is None or not isinstance(messages, list):
            return Response(
                {"error": "agent_id (int yoki 'all') va messages list berilishi kerak"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Kimlarga yuborilishini aniqlash
        if target == "all":
            agents = meeting.agents.all()
        else:
            agents = meeting.agents.filter(id=target)

        if not agents.exists():
            return Response(
                {"error": "Ushbu majlisda bunday agent yo‘q"},
                status=status.HTTP_404_NOT_FOUND
            )

        responses = {}
        for agent in agents:
            mgr = MemoryManager(agent)

            # 1) Har bir user xabarini Transcript va recent.json ga yozish
            for msg in messages:
                Transcript.objects.create(
                    meeting=meeting,
                    speaker="User",
                    content=msg.get("content", ""),
                    timestamp=timezone.now()
                )
                mgr.append_recent({"role": "user", "content": msg.get("content", "")})

            # 2) AI javobini olish
            response_text = query_openrouter(agent.model.code, messages)

            # 3) AI javobini ham Transcript va recent.json ga yozish
            Transcript.objects.create(
                meeting=meeting,
                speaker=agent.name,
                content=response_text,
                timestamp=timezone.now()
            )
            mgr.append_recent({"role": "assistant", "content": response_text})

            # 4) Natijani to‘plab qo‘yish
            responses[agent.id] = {
                "agent_name": agent.name,
                "response": response_text
            }

        return Response({"results": responses}, status=status.HTTP_200_OK)


def parliament_view(request):
    """
    Frontend dashboard: GET /meetings/
    """
    meetings = Meeting.objects.order_by('-date') \
                              .prefetch_related('agents', 'votes', 'transcripts')
    return render(request, 'meetings/parliament.html', {'meetings': meetings})


def session_detail(request, pk):
    """
    Frontend detail view: GET /meetings/<pk>/
    """
    meeting = get_object_or_404(Meeting, pk=pk)

    # Vote natijalarini partiyalarga ko'ra guruhlash
    votes = meeting.votes.select_related('agent__faction')
    faction_stats = {}
    for vote in votes:
        faction = vote.agent.faction
        key = faction.name
        if key not in faction_stats:
            faction_stats[key] = {'count': 0, 'color': faction.color}
        faction_stats[key]['count'] += 1

    total_votes = votes.count() or 1
    for stat in faction_stats.values():
        stat['percent'] = stat['count'] / total_votes * 100

    return render(request, 'meetings/session_detail.html', {
        'meeting': meeting,
        'faction_stats': faction_stats,
        'total_votes': total_votes,
    })
