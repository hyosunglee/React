import os
import time
from common.text_extraction import extract_text_from_file, save_text
from common.sum import extractive_summary, generative_summary, update_meta
from common.vec import add_to_index, get_embedding, search_similar
from common.session import create_session, load_session
from core.app import app

def run_e2e_test():
    """
    Runs an end-to-end test of the paper analysis and comparison session workflow.
    """
    print("Starting end-to-end test...")

    # Clean up previous test runs
    if os.path.exists("index/faiss.index"):
        os.remove("index/faiss.index")

    # 1. Setup: Create dummy paper files
    dummy_paper_1_text = "This is the first dummy paper. It is about machine learning."
    dummy_paper_2_text = "This is the second dummy paper. It is about natural language processing."
    save_text("dummy_paper_1", dummy_paper_1_text)
    save_text("dummy_paper_2", dummy_paper_2_text)
    print("Dummy paper files created.")

    # 2. Paper Processing (simplified version of trainer.py)
    print("Processing papers...")
    for paper_id in ["dummy_paper_1", "dummy_paper_2"]:
        with open(f"data/text/{paper_id}.txt", 'r') as f:
            text = f.read()

        embedding = get_embedding(text)
        summaries = generative_summary(None)
        update_meta(paper_id, summaries, [], [], embedding)
        add_to_index([text])
    print("Papers processed.")

    # 3. Similarity Search
    print("Testing similarity search...")
    distances, indices = search_similar("machine learning")
    print(f"Similarity search results: distances={distances}, indices={indices}")
    assert 0 in indices

    # 4. Session Creation
    print("Testing session creation...")
    session_id = create_session(["dummy_paper_1", "dummy_paper_2"], "E2E Test Session")
    print(f"Session created with ID: {session_id}")
    session_data = load_session(session_id)
    assert session_data is not None

    # 5. API Testing
    print("Testing API endpoints...")
    client = app.test_client()

    # Test GET /papers/{id}
    response = client.get('/papers/dummy_paper_1')
    assert response.status_code == 200

    # Test GET /compare/session/{id}
    response = client.get(f'/compare/session/{session_id}')
    assert response.status_code == 200

    print("End-to-end test complete.")

if __name__ == "__main__":
    run_e2e_test()
