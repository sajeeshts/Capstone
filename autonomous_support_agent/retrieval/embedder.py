"""
Embedding Generator
"""

from langchain_openai import OpenAIEmbeddings

from config.settings import OPENAI_API_KEY


class Embedder:

    def __init__(self):

        self.embedding = OpenAIEmbeddings(

            model="text-embedding-3-small",

            api_key=OPENAI_API_KEY

        )

    def get(self):

        return self.embedding
