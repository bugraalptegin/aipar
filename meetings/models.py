from django.db import models
from agents.models import Agent
from django.db.models.signals import post_save
from django.dispatch import receiver
from memory_manager import MemoryManager

class Meeting(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateTimeField()
    agents = models.ManyToManyField(Agent, related_name='meetings')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.date.date()})"


class Vote(models.Model):
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name='votes')
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE)
    choice = models.CharField(max_length=100)  # e.g. 'Yes', 'No', 'Abstain'

    class Meta:
        unique_together = ('meeting', 'agent')

    def __str__(self):
        return f"{self.agent.name} → {self.choice}"


class Transcript(models.Model):
    meeting = models.ForeignKey(Meeting, on_delete=models.CASCADE, related_name='transcripts')
    speaker = models.CharField(max_length=100)   # agent.name yoki 'System'
    content = models.TextField()
    timestamp = models.DateTimeField()

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        ts = self.timestamp.strftime("%H:%M:%S")
        return f"[{ts}] {self.speaker}: {self.content[:30]}"


# --- SIGNAL HANDLERS TO AUTOMATICALLY WRITE MEMORY ---

@receiver(post_save, sender=Vote)
def record_vote_to_memory(sender, instance, created, **kwargs):
    if not created:
        return
    mgr = MemoryManager(instance.agent)
    mgr.append_permanent({
        "type": "vote",
        "meeting": instance.meeting.title,
        "agent": instance.agent.name,
        "choice": instance.choice,
    })


@receiver(post_save, sender=Transcript)
def record_transcript_to_memory(sender, instance, created, **kwargs):
    if not created:
        return
    # Har bir qatnashuvchi agent uchun recent.json ga qo‘shamiz
    for agent in instance.meeting.agents.all():
        mgr = MemoryManager(agent)
        mgr.append_recent({
            "role": instance.speaker,
            "content": instance.content
        })
