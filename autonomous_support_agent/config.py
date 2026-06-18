"""
==========================================================
Configuration Module

Loads all application settings from the .env file.

Every module in the project should import configuration
from this file instead of directly reading environment
variables.

==========================================================
"""

import os

from dotenv import load_dotenv

# ---------------------------------------------------------
# Load .env
# ---------------------------------------------------------

load_dotenv()

# ---------------------------------------------------------
# OpenAI
# ---------------------------------------------------------

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

OPENAI_TEMPERATURE = float(
    os.getenv(
        "OPENAI_TEMPERATURE",
        "0"
    )
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

# ---------------------------------------------------------
# Logging
# ---------------------------------------------------------

LOG_LEVEL = os.getenv(
    "LOG_LEVEL",
    "INFO"
)

LOG_FOLDER = os.getenv(
    "LOG_FOLDER",
    "logs"
)

# ---------------------------------------------------------
# Knowledge
# ---------------------------------------------------------

KNOWLEDGE_FOLDER = os.getenv(
    "KNOWLEDGE_FOLDER",
    "knowledge/raw"
)

CHUNK_FOLDER = os.getenv(
    "CHUNK_FOLDER",
    "knowledge/processed"
)

FAISS_FOLDER = os.getenv(
    "FAISS_FOLDER",
    "knowledge/faiss"
)

# ---------------------------------------------------------
# Data Files
# ---------------------------------------------------------

ORDER_FILE = os.getenv(
    "ORDER_FILE"
)

CUSTOMER_MEMORY_FILE = os.getenv(
    "CUSTOMER_MEMORY_FILE"
)

LEARNING_MEMORY_FILE = os.getenv(
    "LEARNING_MEMORY_FILE"
)

GLOBAL_LEARNING_FILE = os.getenv(
    "GLOBAL_LEARNING_FILE"
)

RECOMMENDATION_FILE = os.getenv(
    "RECOMMENDATION_FILE"
)

TEST_CASE_FILE = os.getenv(
    "TEST_CASE_FILE"
)

# ---------------------------------------------------------
# Recommendation Engine
# ---------------------------------------------------------

RECOMMENDATION_TRIGGER = int(
    os.getenv(
        "RECOMMENDATION_TRIGGER",
        "10"
    )
)

TOP_K_POLICY_RESULTS = int(
    os.getenv(
        "TOP_K_POLICY_RESULTS",
        "5"
    )
)

# ---------------------------------------------------------
# MCP
# ---------------------------------------------------------

ORDER_MCP_HOST = os.getenv(
    "ORDER_MCP_HOST",
    "localhost"
)

ORDER_MCP_PORT = int(
    os.getenv(
        "ORDER_MCP_PORT",
        "8001"
    )
)

POLICY_MCP_HOST = os.getenv(
    "POLICY_MCP_HOST",
    "localhost"
)

POLICY_MCP_PORT = int(
    os.getenv(
        "POLICY_MCP_PORT",
        "8002"
    )
)

MEMORY_MCP_HOST = os.getenv(
    "MEMORY_MCP_HOST",
    "localhost"
)

MEMORY_MCP_PORT = int(
    os.getenv(
        "MEMORY_MCP_PORT",
        "8003"
    )
)

# ---------------------------------------------------------
# Safety
# ---------------------------------------------------------

ENABLE_GUARDRAILS = (
    os.getenv(
        "ENABLE_GUARDRAILS",
        "true"
    ).lower() == "true"
)

ENABLE_PII_FILTER = (
    os.getenv(
        "ENABLE_PII_FILTER",
        "true"
    ).lower() == "true"
)

ENABLE_POLICY_VALIDATION = (
    os.getenv(
        "ENABLE_POLICY_VALIDATION",
        "true"
    ).lower() == "true"
)

# ---------------------------------------------------------
# LangSmith
# ---------------------------------------------------------

ENABLE_LANGSMITH = (
    os.getenv(
        "ENABLE_LANGSMITH",
        "false"
    ).lower() == "true"
)

LANGCHAIN_API_KEY = os.getenv(
    "LANGCHAIN_API_KEY"
)

LANGCHAIN_PROJECT = os.getenv(
    "LANGCHAIN_PROJECT",
    "Autonomous AI Support Agent"
)

# ---------------------------------------------------------
# Validation
# ---------------------------------------------------------

if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY not found. Please add it to the .env file."
    )
