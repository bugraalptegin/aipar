# meetings/serializers.py
from rest_framework import serializers
from .models import Meeting, Vote, Transcript
from agents.serializers import AgentSerializer

class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = ['id', 'agent', 'choice']

class TranscriptSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transcript
        fields = ['id', 'speaker', 'content', 'timestamp']

class MeetingSerializer(serializers.ModelSerializer):
    agents = AgentSerializer(many=True, read_only=True)
    votes = VoteSerializer(many=True, read_only=True)
    transcripts = TranscriptSerializer(many=True, read_only=True)

    class Meta:
        model = Meeting
        fields = ['id', 'title', 'date', 'agents', 'votes', 'transcripts']
