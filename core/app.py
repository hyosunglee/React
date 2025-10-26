from flask import Flask, jsonify, request
import json
import os
from common.sum import generative_summary, update_meta, extractive_summary
from common.vec import search_similar, get_embedding
from common.logger import setup_logging, get_logger
from common.session import create_session, load_session, update_session

setup_logging('api')
app = Flask(__name__)
logger = get_logger(__name__)

# Paper Endpoints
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

    embedding = get_embedding(text)
    summaries = extractive_summary(text, 5 if mode == 'long' else 3 if mode == 'medium' else 1)

    update_meta(paper_id, {"extractive": summaries}, [], [], embedding)
    logger.info(f"Successfully regenerated summary for paper: {paper_id}")

    return jsonify({"message": f"Summary regenerated for {paper_id}", "summary": summaries})

# Comparison Session Endpoints
@app.route('/compare/session', methods=['POST'])
def create_comparison_session():
    data = request.json
    paper_ids = data.get('paper_ids')
    title = data.get('title')

    if not paper_ids or not title:
        return jsonify({"error": "paper_ids and title are required"}), 400

    session_id = create_session(paper_ids, title)
    logger.info(f"Created new comparison session: {session_id}")
    return jsonify({"session_id": session_id}), 201

@app.route('/compare/session/<string:session_id>', methods=['GET'])
def get_comparison_session(session_id):
    logger.info(f"Request received for session: {session_id}")
    session_data = load_session(session_id)
    if not session_data:
        return jsonify({"error": "Session not found"}), 404

    section_mapping = {
        "Abstract": ["Abstract", "Introduction"],
        "Method": ["Method", "Methodology", "Approach"],
        "Result": ["Result", "Results", "Experiment", "Experiments"],
        "Limit": ["Limit", "Limitations", "Future Work", "Conclusion"]
    }

    papers_data = []
    for paper_id in session_data['paper_ids']:
        meta_path = f"meta/{paper_id}.json"
        paper_info = {"paper_id": paper_id, "sections": {}}
        if os.path.exists(meta_path):
            with open(meta_path, 'r') as f:
                meta = json.load(f)
                # This is a simplified example. A real implementation would parse the paper text
                # to find sections and their content.
                for standard_name, aliases in section_mapping.items():
                    for alias in aliases:
                        if alias in meta.get('summary', {}):
                             paper_info['sections'][standard_name] = meta['summary'][alias]
                             break
        papers_data.append(paper_info)

    session_data['papers'] = papers_data

    logger.info(f"Successfully retrieved session: {session_id}")
    return jsonify(session_data)

@app.route('/compare/session/<string:session_id>', methods=['PATCH'])
def update_comparison_session(session_id):
    updates = request.json
    logger.info(f"Updating session: {session_id} with data: {updates}")
    updated_session = update_session(session_id, updates)
    if not updated_session:
        return jsonify({"error": "Session not found"}), 404

    logger.info(f"Successfully updated session: {session_id}")
    return jsonify(updated_session)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
