"""
==========================================================
Policy Repository

Provides policy retrieval using FAISS.

==========================================================
"""

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from config.settings import (
    OPENAI_API_KEY,
    KNOWLEDGE_FOLDER,
    FAISS_INDEX_PATH
)


class PolicyRepository:

    def __init__(self):

        embeddings = OpenAIEmbeddings(

            model="text-embedding-3-small",

            api_key=OPENAI_API_KEY

        )

        self.vectorstore = FAISS.load_local(

            FAISS_INDEX_PATH,

            embeddings,

            allow_dangerous_deserialization=True

        )

    # ---------------------------------------------------
    # Retrieve Relevant Policies
    # ---------------------------------------------------

    def search(

        self,

        query: str,

        top_k: int = 3

    ):

        documents = self.vectorstore.similarity_search(

            query,

            k=top_k

        )

        return [

            {

                "content": doc.page_content,

                "metadata": doc.metadata

            }

            for doc in documents

        ]
