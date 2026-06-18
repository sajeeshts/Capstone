"""
==========================================================
Build Enterprise FAISS Index

Run:

python scripts/build_faiss_index.py

==========================================================
"""

from config.logging_config import logger
from config.settings import KNOWLEDGE_FOLDER, FAISS_FOLDER

from retrieval.document_loader import DocumentLoader
from retrieval.chunker import Chunker
from retrieval.embedder import Embedder
from retrieval.vector_store import EnterpriseVectorStore


def main():

    logger.info("=" * 60)
    logger.info("BUILDING FAISS INDEX")
    logger.info("=" * 60)

    # --------------------------------------------------
    # Load Documents
    # --------------------------------------------------

    loader = DocumentLoader()

    documents = loader.load(KNOWLEDGE_FOLDER)

    logger.info(f"Loaded {len(documents)} documents")

    if not documents:
        logger.warning(
            "No documents found inside knowledge/raw/"
        )
        return

    # --------------------------------------------------
    # Chunk Documents
    # --------------------------------------------------

    chunker = Chunker()

    chunks = chunker.split(documents)

    logger.info(f"Created {len(chunks)} chunks")

    # --------------------------------------------------
    # Embeddings
    # --------------------------------------------------

    embedder = Embedder()

    embeddings = embedder.get()

    logger.info("Embedding model loaded")

    # --------------------------------------------------
    # Build Vector Store
    # --------------------------------------------------

    store = EnterpriseVectorStore(embeddings)

    store.build(

        chunks,

        FAISS_FOLDER

    )

    logger.info("FAISS index created successfully")

    logger.info("=" * 60)
    logger.info("COMPLETED")
    logger.info("=" * 60)


if __name__ == "__main__":

    main()
