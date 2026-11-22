
from flask import Blueprint, request, jsonify, current_app
from pathlib import Path
from werkzeug.utils import secure_filename

from modules.document_loader import validate_document
from modules.text_extractor import extract_text
from modules.chunking import chunk_text
from modules.embeddings import generate_embeddings
from modules.retrieval_store import add_documents

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/upload", methods=["POST"])
def upload_document():

    if "file" not in request.files:
        return jsonify({"error": "No file was provided"}), 400

    file = request.files["file"]

    if not file.filename:
        return jsonify({"error": "Filename is empty"}), 400

    filename = secure_filename(file.filename)

    upload_folder = Path(current_app.config["UPLOAD_FOLDER"])
    upload_folder.mkdir(parents=True, exist_ok=True)

    file_path = upload_folder / filename

    try:
        validate_document(file_path)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    try:
        file.save(file_path)

        text = extract_text(file_path)

        if not text.strip():
            return jsonify({"error": "No text could be extracted"}), 400

        chunks = chunk_text(text)

        # Attach the filename to every chunk for source tracking
        chunks = [
            f"Source: {filename}\n{chunk}"
            for chunk in chunks
        ]

        embeddings = generate_embeddings(chunks)

        add_documents(chunks, embeddings)
        print("UPLOAD PIPELINE COMPLETED:", len(chunks), "chunks")
        return jsonify({
            "message": "Document processed and indexed successfully",
            "filename": filename,
            "chunks_created": len(chunks)
        }), 200

    except Exception as error:
        return jsonify({
            "error": f"Document processing failed: {str(error)}"
        }), 500
