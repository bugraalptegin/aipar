# agents/serializers.py
from rest_framework import serializers
from .models import Agent, ModelID, Faction, Ideology

class IdeologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Ideology
        fields = ['id', 'code', 'name']

class FactionSerializer(serializers.ModelSerializer):
    ideologies = IdeologySerializer(many=True)
    class Meta:
        model = Faction
        fields = ['id', 'name', 'color_code', 'ideologies']

class ModelIDSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelID
        fields = ['id', 'name', 'code']

class AgentSerializer(serializers.ModelSerializer):
    model = ModelIDSerializer()
    faction = FactionSerializer()

    class Meta:
        model = Agent
        fields = ['id', 'name', 'model', 'faction', 'persona']
