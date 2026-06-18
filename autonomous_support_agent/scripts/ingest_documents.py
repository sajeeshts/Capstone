"""
==========================================================

Enterprise Knowledge Ingestion

Purpose:
- Scan knowledge/raw/
- Detect new or modified documents
- Build/Refresh the FAISS index

Usage:

python scripts/ingest_documents.py

==========================================================
"""

import os
import hashlib

from config.logging_config import logger
from config.settings import KNOWLEDGE_FOLDER

from retrieval.document_loader import DocumentLoader
from retrieval.chunker import Chunker
from retrieval.embedder import Embedder
from retrieval.vector_store import EnterpriseVectorStore

# ----------------------------------------------------------
# Hash Utilities
# ----------------------------------------------------------

HASH_FILE = "knowledge/document_hashes.txt"


def calculate_hash(filepath):

    sha = hashlib.sha256()

    with open(filepath, "rb") as file:

        while True:

            data = file.read(8192)

            if not data:

                break

            sha.update(data)

    return sha.hexdigest()


def load_existing_hashes():

    hashes = {}

    if not os.path.exists(HASH_FILE):

        return hashes

    with open(HASH_FILE, "r") as file:

        for line in file:

            filename, value = line.strip().split("|")

            hashes[filename] = value

    return hashes


def save_hashes(hashes):

    with open(HASH_FILE, "w") as file:

        for name, value in hashes.items():

            file.write(

                f"{name}|{value}\n"

            )


# ----------------------------------------------------------
# Main
# ----------------------------------------------------------

def main():

    logger.info("=" * 60)
    logger.info("DOCUMENT INGESTION STARTED")
    logger.info("=" * 60)

    previous_hashes = load_existing_hashes()

    current_hashes = {}

    modified = False

    for filename in os.listdir(KNOWLEDGE_FOLDER):

        filepath = os.path.join(

            KNOWLEDGE_FOLDER,

            filename

        )

        if not os.path.isfile(filepath):

            continue

        file_hash = calculate_hash(filepath)

        current_hashes[filename] = file_hash

        if previous_hashes.get(filename) != file_hash:

            logger.info(

                f"Detected new/updated document: {filename}"

            )

            modified = True

    if not modified:

        logger.info(

            "No new documents detected."

        )

        return

    # ------------------------------------------------------
    # Load Documents
    # ------------------------------------------------------

    loader = DocumentLoader()

    documents = loader.load(

        KNOWLEDGE_FOLDER

    )

    logger.info(

        f"Loaded {len(documents)} documents."

    )

    # ------------------------------------------------------
    # Chunk Documents
    # ------------------------------------------------------

    chunker = Chunker()

    chunks = chunker.split(

        documents

    )

    logger.info(

        f"Generated {len(chunks)} chunks."

    )

    # ------------------------------------------------------
    # Embeddings
    # ------------------------------------------------------

    embedder = Embedder()

    embeddings = embedder.get()

    # ------------------------------------------------------
    # Build FAISS
    # ------------------------------------------------------

    vector_store = EnterpriseVectorStore(

        embeddings

    )

    vector_store.build(

        chunks,

        "knowledge/faiss_index"

    )

    # ------------------------------------------------------
    # Save Hashes
    # ------------------------------------------------------

    save_hashes(

        current_hashes

    )

    logger.info("=" * 60)
    logger.info("INGESTION COMPLETED")
    logger.info("=" * 60)


if __name__ == "__main__":

    main()
