from sklearn.feature_extraction.text import TfidfVectorizer
from heapq import nlargest
from common.logger import get_logger
import json

logger = get_logger(__name__)

def extractive_summary(text, n):
    """
    Generates an extractive summary using TF-IDF.
    """
    logger.info("Generating extractive summary.")
    sentences = text.split('. ')
    if not sentences:
        logger.warning("Text for extractive summary is empty.")
        return []

    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(sentences)
    sentence_scores = tfidf_matrix.sum(axis=1)

    # Get the top n sentences
    top_sentence_indices = nlargest(n, range(len(sentences)), key=lambda i: sentence_scores[i])
    summary = [sentences[i] for i in sorted(top_sentence_indices)]
    logger.info("Extractive summary generated successfully.")
    return summary

def generative_summary(sections):
    """
    Generates a generative summary.
    This is a mocked function that returns pre-defined summaries.
    """
    logger.info("Generating generative summary.")
    # In a real implementation, this would call an LLM.
    # The 'sections' argument is a placeholder.
    summaries = {
        "short": "This is a short summary.",
        "medium": "This is a medium-length summary that provides more detail.",
        "long": "This is a long and comprehensive summary that covers all the key points in the document."
    }
    logger.info("Generative summary generated successfully.")
    return summaries

def update_meta(paper_id, summaries, highlights, tags, embedding):
    """
    Updates the paper's meta file with generated summaries, highlights, tags, and embedding.
    """
    logger.info(f"Updating meta file for paper: {paper_id}")
    meta_path = f"meta/{paper_id}.json"
    try:
        with open(meta_path, 'r') as f:
            meta = json.load(f)
    except FileNotFoundError:
        meta = {}

    meta.update({
        "summary": summaries,
        "highlights": highlights,
        "tags": tags,
        "embedding": embedding.tolist(),
        "version": {
            "summarizer": "0.1.0",
            "embedder": "0.1.0"
        }
    })

    with open(meta_path, 'w') as f:
        json.dump(meta, f, indent=4)
    logger.info(f"Meta file for paper: {paper_id} updated successfully.")
