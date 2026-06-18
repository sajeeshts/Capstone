"""
============================================================
graph/state.py

Shared LangGraph State

============================================================
"""

from typing import TypedDict, Dict, List, Any


class SupportState(TypedDict, total=False):
    """
    Shared state passed between all LangGraph agents.

    Using total=False allows each agent to progressively
    add fields to the state without requiring every key
    to exist from the beginning.
    """

    # =====================================================
    # Customer Information
    # =====================================================

    customer_id: str
    order_id: str
    query: str

    # =====================================================
    # Intent Agent
    # =====================================================

    intent: str
    intent_confidence: float

    # =====================================================
    # Enterprise Context
    # =====================================================

    context: Dict[str, Any]

    # =====================================================
    # Decision Agent
    # =====================================================

    decision: str
    confidence: float
    escalation_reason: str

    # =====================================================
    # Response Agent
    # =====================================================

    response: str

    # =====================================================
    # Feedback Agent
    # =====================================================

    feedback_rating: str
    feedback_comment: str
    feedback: str
    feedback_analysis: Dict[str, Any]

    # =====================================================
    # Learning Agent
    # =====================================================

    recommendation_generated: Any
    learning_completed: bool

    # =====================================================
    # Memory
    # =====================================================

    customer_learning: List[Any]
    global_learning: Dict[str, Any]
    recommendation: Dict[str, Any]

    # =====================================================
    # MCP / Retrieval
    # =====================================================

    mcp_context: Dict[str, Any]
    retrieved_documents: List[Any]

    # =====================================================
    # Debug / Audit
    # =====================================================

    logs: List[str]
    error: str
