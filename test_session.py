from common.session import create_session, load_session, update_session

# Test create_session
paper_ids = ["arxiv:2401.12345", "doi:10.1000/j.jmlr..."]
title = "Self-supervised Vision Comparison"
session_id = create_session(paper_ids, title)
print(f"Session created with ID: {session_id}")

# Test load_session
session_data = load_session(session_id)
print(f"Loaded session data: {session_data}")

# Test update_session
updates = {
    "notes": ["This is a new note."],
    "columns": ["Abstract", "Methodology", "Results", "Limitations"]
}
updated_session = update_session(session_id, updates)
print(f"Updated session data: {updated_session}")
