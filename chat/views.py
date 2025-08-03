# chat/views.py

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from agents.models import Agent
from .utils import query_openrouter
from memory_manager import MemoryManager


class ChatView(APIView):
    """
    POST /api/chat/
    Body:
    {
        "agent_id": <int>,
        "messages": [
            {"role": "user", "content": "..."},
            ... 
        ]
    }
    """

    def post(self, request):
        agent_id = request.data.get('agent_id')
        messages = request.data.get('messages', [])

        # 1) agent_id berilganligini tekshirish
        if agent_id is None:
            return Response(
                {"error": "Missing 'agent_id' in request body"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2) Agentni olish
        try:
            agent = Agent.objects.get(pk=agent_id)
        except Agent.DoesNotExist:
            return Response(
                {"error": "Agent not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        # 3) MemoryManager yaratib, oxirgi foydalanuvchi xabarini recent.json ga yozish
        mem = MemoryManager(agent)
        if isinstance(messages, list) and messages:
            last_msg = messages[-1]
            mem.append_recent(last_msg)

        # 4) OpenRouter orqali javob olish
        response_text = query_openrouter(agent.model.code, messages)

        # 5) Agent javobini ham recent.json ga yozish
        mem.append_recent({"role": "assistant", "content": response_text})

        # 6) Javobni qaytarish
        return Response(
            {"response": response_text},
            status=status.HTTP_200_OK
        )
