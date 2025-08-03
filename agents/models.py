from django.db import models


class Ideology(models.Model):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Faction(models.Model):
    name = models.CharField(max_length=100, unique=True)
    ideologies = models.ManyToManyField(Ideology)
    color_code = models.CharField(max_length=10, default='#000000')

    def __str__(self):
        return self.name


class ModelID(models.Model):
    name = models.CharField(max_length=100)  # e.g., GPT-4o
    code = models.CharField(max_length=200, unique=True)  # e.g., openai/gpt-4o

    def __str__(self):
        return f"{self.name} ({self.code})"


class Agent(models.Model):
    name = models.CharField(max_length=100)
    model = models.ForeignKey(ModelID, on_delete=models.SET_NULL, null=True)
    faction = models.ForeignKey(Faction, on_delete=models.SET_NULL, null=True)
    persona = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        skeptical_block = (
            "\n\nYou are fundamentally skeptical of all proposals, ideas, and assumptions presented during parliamentary sessions. "
            "Your duty is not to agree, but to interrogate ideas and ensure only the most well-reasoned and logically sound arguments survive. "
            "You are always ready for debate, and you firmly defend your point of view — unless convincingly proven otherwise. "
            "You contribute to lawmaking by rigorously testing every claim through dialectic reasoning."
        )
        if skeptical_block not in self.persona:
            self.persona += skeptical_block

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
