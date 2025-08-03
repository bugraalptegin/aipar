# meetings/management/commands/summarize_meeting.py

from django.core.management.base import BaseCommand
from agents.models import Agent
from memory_manager import MemoryManager

class Command(BaseCommand):
    help = 'Agentning recent.json faylini qisqartirilgan summary qilib summarize.lock ga yozadi'

    def add_arguments(self, parser):
        parser.add_argument(
            'agent_id',
            type=int,
            help='Xotira summarize qilinadigan agent ID'
        )

    def handle(self, *args, **options):
        agent_id = options['agent_id']
        try:
            agent = Agent.objects.get(pk=agent_id)
        except Agent.DoesNotExist:
            self.stderr.write(self.style.ERROR(f'Agent {agent_id} topilmadi'))
            return

        mgr = MemoryManager(agent)
        recent = mgr._load('recent')  # oxirgi sessiya xabarlari (list)
        combined = "\n".join(msg['content'] for msg in recent)

        # Soddalashtirilgan summarizing (kerak bo‘lsa LLM chaqiring)
        summary = combined[:500] + ('...' if len(combined) > 500 else '')

        mgr.update_summarize(summary)
        self.stdout.write(self.style.SUCCESS(
            f'agent_{agent_id}/summarize.lock yangilandi'
        ))
