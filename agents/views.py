from rest_framework import viewsets
from .models import Agent, Faction, Ideology, ModelID
from .serializers import AgentSerializer, FactionSerializer, IdeologySerializer, ModelIDSerializer

class AgentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Agent.objects.all()
    serializer_class = AgentSerializer

class FactionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Faction.objects.all()
    serializer_class = FactionSerializer

class IdeologyViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Ideology.objects.all()
    serializer_class = IdeologySerializer

class ModelIDViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ModelID.objects.all()
    serializer_class = ModelIDSerializer
