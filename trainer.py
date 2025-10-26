import os
import time
from common.text_extraction import extract_text_from_file, save_text
from common.sum import extractive_summary, generative_summary, update_meta
from common.vec import add_to_index, get_embedding

def process_papers():
    """
    Processes new papers in the data/text directory.
    """
    # In a real application, we would have a more robust way of tracking processed files.
    # For now, we'll just process all files in the directory.

    text_files = [f for f in os.listdir('data/text') if f.endswith('.txt')]

    for filename in text_files:
        paper_id = os.path.splitext(filename)[0]
        filepath = os.path.join('data/text', filename)

        print(f"Processing paper: {paper_id}")

        with open(filepath, 'r') as f:
            text = f.read()

        # Summarization
        ext_summary = extractive_summary(text, 3)
        gen_summaries = generative_summary(None)

        # Tags and highlights (placeholders)
        tags = ["tag1", "tag2"]
        highlights = ext_summary

        # Embedding
        embedding = get_embedding(text)

        # Update metadata
        update_meta(paper_id, gen_summaries, highlights, tags, embedding)

        # Add to FAISS index
        add_to_index([text])

if __name__ == "__main__":
    while True:
        print("Starting trainer cycle...")
        process_papers()
        print("Trainer cycle complete. Sleeping for 1 hour.")
        time.sleep(3600)
