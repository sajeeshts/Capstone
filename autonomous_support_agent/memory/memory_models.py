from dataclasses import dataclass
from typing import List


@dataclass
class CustomerProfile:

    customer_id: str

    complaint_count: int

    interaction_count: int

    preferred_response: str

    last_feedback: str

    last_order: str


@dataclass
class LearningCase:

    customer_id: str

    order_id: str

    intent: str

    query: str

    ai_decision: str

    correct_decision: str

    feedback: str

    learning_reason: str


@dataclass
class Recommendation:

    intent: str

    recommendation: str

    confidence: float

    sample_size: int


@dataclass
class PolicyDocument:

    source: str

    page: int

    content: str
