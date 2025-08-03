import os, json, threading
from pathlib import Path
from agents.models import Agent

BASE_DIR = Path(__file__).parent
LOCK = threading.Lock()

class MemoryManager:
    """
    Har bir agent uchun uch turdagi xotira:
    - recent.json: joriy sessiya kontekstlari (oxirgi 20 xabar)
    - permanent.json: muhim qarorlar va hujjatlar
    - summarize.lock: faqat o‘qish uchun, qisqa summarized kontekst
    """
    def __init__(self, agent: Agent):
        self.agent = agent
        self.dir = BASE_DIR / f"agent_{agent.id}"
        self.dir.mkdir(exist_ok=True)
        self.paths = {
            'recent': self.dir / 'recent.json',
            'permanent': self.dir / 'permanent.json',
            'summarize': self.dir / 'summarize.lock',
        }
        for key, path in self.paths.items():
            if not path.exists():
                initial = [] if key != 'summarize' else ''
                path.write_text(json.dumps(initial) if key != 'summarize' else initial)

    def append_recent(self, message: dict):
        with LOCK:
            data = self._load('recent')
            data.append(message)
            data = data[-20:]
            self._save('recent', data)

    def append_permanent(self, record: dict):
        with LOCK:
            data = self._load('permanent')
            data.append(record)
            self._save('permanent', data)

    def read_summarize(self) -> str:
        return self.paths['summarize'].read_text()

    def update_summarize(self, summary: str):
        with LOCK:
            # overwrite with new summary, never delete
            self.paths['summarize'].write_text(summary)

    def _load(self, key: str):
        content = self.paths[key].read_text()
        return json.loads(content) if key in ['recent', 'permanent'] else content

    def _save(self, key: str, data):
        text = json.dumps(data, indent=2) if key in ['recent', 'permanent'] else data
        self.paths[key].write_text(text)