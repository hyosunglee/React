import os
import time
from common.text_extraction import extract_text_from_file, save_text
from common.sum import extractive_summary, generative_summary, update_meta
from common.vec import add_to_index, get_embedding
from common.logger import setup_logging, get_logger

setup_logging('trainer')
logger = get_logger(__name__)

def process_papers():
    """
    Processes new papers in the data/text directory.
    """
    logger.info("Starting paper processing.")
    # In a real application, we would have a more robust way of tracking processed files.
    # For now, we'll just process all files in the directory.

    text_files = [f for f in os.listdir('data/text') if f.endswith('.txt')]
    logger.info(f"Found {len(text_files)} papers to process.")

    for filename in text_files:
        paper_id = os.path.splitext(filename)[0]
        filepath = os.path.join('data/text', filename)

        logger.info(f"Processing paper: {paper_id}")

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

    logger.info("Paper processing complete.")

if __name__ == "__main__":
    while True:
        logger.info("Starting trainer cycle...")
        process_papers()
        logger.info("Trainer cycle complete. Sleeping for 1 hour.")
        time.sleep(3600)
