from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os
from common.logger import get_logger

logger = get_logger(__name__)

MODEL_NAME = 'sentence-transformers/all-MiniLM-L6-v2'
model = SentenceTransformer(MODEL_NAME)
INDEX_PATH = "index/faiss.index"

def get_embedding(text):
    """
    Generates an embedding for the given text.
    """
    logger.info("Generating embedding.")
    embedding = model.encode(text)
    logger.info("Embedding generated successfully.")
    return embedding

def build_index(documents):
    """
    Builds a FAISS index from a list of documents.
    """
    logger.info("Building FAISS index.")
    embeddings = model.encode(documents)
    d = embeddings.shape[1]
    index = faiss.IndexFlatL2(d)
    index.add(embeddings)
    faiss.write_index(index, INDEX_PATH)
    logger.info("FAISS index built and saved successfully.")
    return index

def add_to_index(new_documents):
    """
    Adds new documents to an existing FAISS index.
    """
    logger.info(f"Adding {len(new_documents)} new documents to the index.")
    if os.path.exists(INDEX_PATH):
        index = faiss.read_index(INDEX_PATH)
        new_embeddings = model.encode(new_documents)
        index.add(new_embeddings)
        faiss.write_index(index, INDEX_PATH)
        logger.info("New documents added to the index successfully.")
    else:
        logger.warning("FAISS index not found. Building a new one.")
        build_index(new_documents)

def search_similar(query, k=5):
    """
    Searches the FAISS index for the top-k most similar documents to the query.
    """
    logger.info(f"Searching for similar documents to query: {query}")
    if not os.path.exists(INDEX_PATH):
        logger.error("FAISS index not found.")
        return [], []

    index = faiss.read_index(INDEX_PATH)
    query_embedding = model.encode([query])
    distances, indices = index.search(query_embedding, k)
    logger.info(f"Found {len(indices)} similar documents.")
    return distances.flatten().tolist(), indices.flatten().tolist()
