import json
import os
from pathlib import Path
from typing import List, Dict

# Simple file‑based chat history storage (for demo purposes).
# In production you'd use a database.

_HISTORY_DIR = Path("./chat_history")
_HISTORY_DIR.mkdir(parents=True, exist_ok=True)

def _history_file() -> Path:
    return _HISTORY_DIR / "history.json"

def load_history() -> List[Dict]:
    """Load the chat history from disk.
    Returns an empty list if no history exists.
    """
    file_path = _history_file()
    if not file_path.is_file():
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def append_entry(entry: Dict) -> None:
    """Append a single chat entry (query/answer) to the history file.
    The entry should be a dict with at least `query` and `answer` keys.
    """
    history = load_history()
    history.append(entry)
    with open(_history_file(), "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)

def clear_history() -> None:
    """Delete all stored chat history.
    Useful for tests or resetting the state.
    """
    file_path = _history_file()
    if file_path.is_file():
        file_path.unlink()
