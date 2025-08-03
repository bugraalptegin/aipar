from django.contrib import admin
from .models import Meeting, Vote, Transcript

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'created_at')
    list_filter = ('date',)
    search_fields = ('title',)

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('meeting', 'agent', 'choice')
    list_filter = ('choice',)
    search_fields = ('agent__name',)

@admin.register(Transcript)
class TranscriptAdmin(admin.ModelAdmin):
    list_display = ('meeting', 'speaker', 'timestamp')
    list_filter = ('timestamp',)
    search_fields = ('speaker', 'content')
