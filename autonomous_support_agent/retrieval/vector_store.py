"""
Enterprise Vector Store
"""

from langchain_community.vectorstores import FAISS


class EnterpriseVectorStore:

    def __init__(

        self,

        embeddings

    ):

        self.embeddings = embeddings

    def build(

        self,

        chunks,

        path

    ):

        db = FAISS.from_documents(

            chunks,

            self.embeddings

        )

        db.save_local(path)

        return db

    def load(

        self,

        path

    ):

        return FAISS.load_local(

            path,

            self.embeddings,

            allow_dangerous_deserialization=True

        )
