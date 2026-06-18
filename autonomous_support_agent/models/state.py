"""
==========================================================
State Model

Shared state used by every LangGraph agent.

This state flows through the complete workflow:

Customer
    ↓
Intent & Context Agent
    ↓
Decision Agent
    ↓
Response Agent
    ↓
Feedback Agent
    ↓
Learning Agent

==========================================================
"""

from typing import TypedDict
from typing import Dict
from typing import List
from typing import Any


class SupportState(TypedDict):

    # ======================================================
    # Customer Information
    # ======================================================

    customer_id: str

    order_id: str

    query: str

    # ======================================================
    # Intent
    # ======================================================

    intent: str

    # ======================================================
    # Context
    # ======================================================

    context: Dict[str, Any]

    # context contains:
    #
    # {
    #     "order": {},
    #     "customer_memory": {},
    #     "policy": [],
    #     "global_learning": {},
    #     "recommendation": {}
    # }

    # ======================================================
    # Decision
    # ======================================================

    decision: str

    confidence: float

    escalation_reason: str

    reasoning: str

    # ======================================================
    # Response
    # ======================================================

    response: str

    # ======================================================
    # Feedback
    # ======================================================

    feedback_rating: str

    feedback: str

    # ======================================================
    # Learning
    # ======================================================

    learning_updated: bool

    recommendation_generated: bool

    # ======================================================
    # Monitoring
    # ======================================================

    execution_trace: List[str]

    # ======================================================
    # Error Handling
    # ======================================================

    error: str
