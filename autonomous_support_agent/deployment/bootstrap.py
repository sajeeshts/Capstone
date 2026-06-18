"""
==========================================================

Application Bootstrap

Creates all application components.

==========================================================
"""

from config.logging_config import logger

from deployment.dependency import DependencyContainer

from enterprise_mcp.client import EnterpriseMCPClient

# Uncomment when HybridRetriever is available
# from retrieval.hybrid_retriever import HybridRetriever

from memory.memory_manager import MemoryManager

from learning.learning_engine import LearningEngine

from agents.intent_context_agent import IntentContextAgent
from agents.decision_agent import DecisionAgent
from agents.response_agent import ResponseAgent
from agents.feedback_agent import FeedbackAgent
from agents.learning_agent import LearningAgent


class Bootstrap:

    def __init__(self):
        logger.info("Bootstrap started")

    def initialize(self):

        # ------------------------------------
        # MCP Client
        # ------------------------------------

        mcp_client = EnterpriseMCPClient()

        logger.info("MCP Client initialized")

        # ------------------------------------
        # Enterprise Retriever
        # ------------------------------------

        # Uncomment when HybridRetriever is implemented
        # retriever = HybridRetriever()

        retriever = None

        logger.info("Retriever initialized")

        # ------------------------------------
        # Memory Manager
        # ------------------------------------

        memory_manager = MemoryManager()

        logger.info("Memory Manager initialized")

        # ------------------------------------
        # Learning Engine
        # ------------------------------------

        learning_engine = LearningEngine(
            memory_manager=memory_manager
        )

        logger.info("Learning Engine initialized")

        # ------------------------------------
        # AI Agents
        # ------------------------------------

        intent_agent = IntentContextAgent(
            mcp_client=mcp_client
        )

        decision_agent = DecisionAgent()

        response_agent = ResponseAgent()

        feedback_agent = FeedbackAgent()

        learning_agent = LearningAgent(
            learning_engine=learning_engine
        )

        logger.info("Agents initialized")

        # ------------------------------------
        # Dependency Container
        # ------------------------------------

        dependencies = DependencyContainer(
            mcp_client=mcp_client,
            retriever=retriever,
            memory_manager=memory_manager,
            learning_engine=learning_engine,
            intent_agent=intent_agent,
            decision_agent=decision_agent,
            response_agent=response_agent,
            feedback_agent=feedback_agent,
            learning_agent=learning_agent
        )

        logger.info("Bootstrap completed")

        return dependencies
