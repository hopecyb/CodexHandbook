import json

from ..config import DATA_FILE


def load_tasks():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))
