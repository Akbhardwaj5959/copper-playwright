import json
from pathlib import Path

def load_json(file_path: Path, default=None):
    try:
        if file_path.exists():
            return json.loads(file_path.read_text())
    except Exception:
        pass
    return default

def save_json(file_path: Path, data):
    try:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(json.dumps(data, indent=2))
    except Exception as e:
        print(f"Warning: saving {file_path} failed: {e}")

def load_last_seen(last_seen_file: Path):
    return load_json(last_seen_file, None)

def save_last_seen(last_seen_file: Path, last_id: str):
    save_json(last_seen_file, last_id)

def load_processed(processed_file: Path):
    data = load_json(processed_file, [])
    return set(data or [])

def save_processed(processed_file: Path, processed_set: set):
    save_json(processed_file, list(processed_set))
