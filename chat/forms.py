from django import forms
from agents.models import Agent

class ChatForm(forms.Form):
    agent = forms.ModelChoiceField(queryset=Agent.objects.all(), label="Agentni tanlang")
    message = forms.CharField(widget=forms.Textarea(attrs={'rows': 2}), label="Sizning savolingiz")
