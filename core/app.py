from flask import Flask, jsonify, request
import json
import os
from common.sum import generative_summary, update_meta, extractive_summary
from common.vec import search_similar
from common.logger import setup_logging, get_logger

setup_logging()
app = Flask(__name__)
logger = get_logger(__name__)

@app.route('/papers/<string:paper_id>', methods=['GET'])
def get_paper(paper_id):
    logger.info(f"Request received for paper: {paper_id}")
    meta_path = f"meta/{paper_id}.json"
    if not os.path.exists(meta_path):
        logger.warning(f"Paper not found: {paper_id}")
        return jsonify({"error": "Paper not found"}), 404

    with open(meta_path, 'r') as f:
        meta = json.load(f)
    logger.info(f"Successfully retrieved paper: {paper_id}")
    return jsonify(meta)

@app.route('/papers/<string:paper_id>/similar', methods=['GET'])
def get_similar_papers(paper_id):
    logger.info(f"Request received for similar papers to: {paper_id}")
    text_path = f"data/text/{paper_id}.txt"
    if not os.path.exists(text_path):
        logger.warning(f"Text for paper not found: {paper_id}")
        return jsonify({"error": "Text for paper not found"}), 404

    with open(text_path, 'r') as f:
        text = f.read()

    distances, indices = search_similar(text)
    logger.info(f"Found {len(indices)} similar papers for: {paper_id}")
    return jsonify({"distances": distances, "indices": indices})

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('q')
    logger.info(f"Search request received with query: {query}")
    if not query:
        logger.warning("Search request received without a query parameter")
        return jsonify({"error": "Query parameter 'q' is required"}), 400

    distances, indices = search_similar(query)
    logger.info(f"Search found {len(indices)} results for query: {query}")
    return jsonify({"distances": distances, "indices": indices})

@app.route('/papers/<string:paper_id>/summarize', methods=['POST'])
def summarize_paper(paper_id):
    mode = request.args.get('mode', 'medium')
    logger.info(f"Summarization request received for paper: {paper_id} with mode: {mode}")
    if mode not in ['short', 'medium', 'long']:
        logger.warning(f"Invalid summarization mode: {mode}")
        return jsonify({"error": "Invalid mode"}), 400

    text_path = f"data/text/{paper_id}.txt"
    if not os.path.exists(text_path):
        logger.warning(f"Text for paper not found: {paper_id}")
        return jsonify({"error": "Text for paper not found"}), 404

    with open(text_path, 'r') as f:
        text = f.read()

    # Using extractive for on-demand, generative for batch
    summaries = extractive_summary(text, 5 if mode == 'long' else 3 if mode == 'medium' else 1)

    # Update the meta file with the new summary
    update_meta(paper_id, {"extractive": summaries}, [], [])
    logger.info(f"Successfully regenerated summary for paper: {paper_id}")

    return jsonify({"message": f"Summary regenerated for {paper_id}", "summary": summaries})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
