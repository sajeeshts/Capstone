"""
==========================================================

Enterprise Document Loader

Supports

PDF

DOCX

TXT

Markdown

==========================================================
"""

from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    UnstructuredWordDocumentLoader
)


class DocumentLoader:

    def load(

        self,

        folder

    ):

        documents = []

        folder = Path(folder)

        for file in folder.glob("*"):

            suffix = file.suffix.lower()

            if suffix == ".pdf":

                loader = PyPDFLoader(str(file))

            elif suffix == ".txt":

                loader = TextLoader(str(file))

            elif suffix == ".docx":

                loader = UnstructuredWordDocumentLoader(str(file))

            else:

                continue

            documents.extend(

                loader.load()

            )

        return documents
