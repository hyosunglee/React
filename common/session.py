import json
import os
import time
from datetime import datetime

SESSIONS_DIR = 'sessions'
if not os.path.exists(SESSIONS_DIR):
    os.makedirs(SESSIONS_DIR)

def create_session(paper_ids, title):
    """
    Creates a new comparison session and saves it as a JSON file.
    """
    session_id = f"cmp_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    session_data = {
        "session_id": session_id,
        "title": title,
        "paper_ids": paper_ids,
        "created_at": int(time.time()),
        "columns": ["Abstract", "Method", "Result", "Limit"],
        "notes": []
    }

    filepath = os.path.join(SESSIONS_DIR, f"{session_id}.json")
    with open(filepath, 'w') as f:
        json.dump(session_data, f, indent=4)

    return session_id

def load_session(session_id):
    """
    Loads a session from a JSON file.
    """
    filepath = os.path.join(SESSIONS_DIR, f"{session_id}.json")
    if not os.path.exists(filepath):
        return None

    with open(filepath, 'r') as f:
        return json.load(f)

def update_session(session_id, updates):
    """
    Updates an existing session.
    """
    session_data = load_session(session_id)
    if not session_data:
        return None

    session_data.update(updates)

    filepath = os.path.join(SESSIONS_DIR, f"{session_id}.json")
    with open(filepath, 'w') as f:
        json.dump(session_data, f, indent=4)

    return session_data
