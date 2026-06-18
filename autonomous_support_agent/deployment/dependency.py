"""
==========================================================

Dependency Container

Stores all shared application objects.

==========================================================
"""

from dataclasses import dataclass
from typing import Any

from enterprise_mcp.client import EnterpriseMCPClient

from memory.memory_manager import MemoryManager
from learning.learning_engine import LearningEngine

from agents.intent_context_agent import IntentContextAgent
from agents.decision_agent import DecisionAgent
from agents.response_agent import ResponseAgent
from agents.feedback_agent import FeedbackAgent
from agents.learning_agent import LearningAgent


@dataclass
class DependencyContainer:

    # MCP
    mcp_client: EnterpriseMCPClient

    # Retriever
    retriever: Any

    # Memory
    memory_manager: MemoryManager

    # Learning
    learning_engine: LearningEngine

    # Agents
    intent_agent: IntentContextAgent
    decision_agent: DecisionAgent
    response_agent: ResponseAgent
    feedback_agent: FeedbackAgent
    learning_agent: LearningAgent
