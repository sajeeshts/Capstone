"""
==========================================================
Application Settings

Loads all configuration from environment variables.

==========================================================
"""

import os

from dotenv import load_dotenv

load_dotenv()

# --------------------------------------------------
# Application
# --------------------------------------------------

APP_NAME = "Enterprise Autonomous AI Support Agent"

APP_TITLE = APP_NAME

APP_VERSION = "1.0.0"

APP_ICON = "🤖"

PAGE_LAYOUT = "wide"


# ==========================================================
# OpenAI
# ==========================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

LLM_MODEL = os.getenv(

    "LLM_MODEL",

    "gpt-4o-mini"

)

TEMPERATURE = float(

    os.getenv(

        "TEMPERATURE",

        "0"

    )

)

# ==========================================================
# Embedding Model
# ==========================================================

EMBEDDING_MODEL = os.getenv(

    "EMBEDDING_MODEL",

    "text-embedding-3-small"

)

# ==========================================================
# Knowledge
# ==========================================================

KNOWLEDGE_FOLDER = "knowledge/raw"

FAISS_FOLDER = "knowledge/faiss_index"

FAISS_INDEX_PATH = FAISS_FOLDER

CHUNK_SIZE = 800

CHUNK_OVERLAP = 150

# ==========================================================
# Data
# ==========================================================

DATA_FOLDER = "data"

ORDERS_FILE = "data/orders.json"

CUSTOMER_MEMORY_FILE = "data/customer_memory.json"

LEARNING_MEMORY_FILE = "data/learning_memory.json"

GLOBAL_LEARNING_FILE = "data/global_learning.json"

RECOMMENDATION_FILE = "data/recommendation_memory.json"

# ==========================================================
# Logging
# ==========================================================

LOG_FOLDER = "logs"
LOG_LEVEL = "INFO"

LANGSMITH = True

LANGFUSE = False

# ==========================================================
# Streamlit
# ==========================================================

APP_TITLE = "Enterprise Autonomous AI Support Agent"

APP_ICON = "🤖"

PAGE_LAYOUT = "wide"

# ==========================================================
# Decision Thresholds
# ==========================================================

AUTO_RESOLVE_THRESHOLD = 0.90

AUTO_ESCALATE_THRESHOLD = 0.75

RECOMMENDATION_THRESHOLD = 0.85
