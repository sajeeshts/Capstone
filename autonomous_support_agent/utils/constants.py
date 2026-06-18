"""
==========================================================
Application Constants

This file centralizes all constants used throughout the
Enterprise Autonomous AI Support Agent.

Avoid hardcoding strings in agents.

==========================================================
"""

# ==========================================================
# Customer Intents
# ==========================================================

INTENT_ORDER_STATUS = "Order Status"

INTENT_REFUND = "Refund Request"

INTENT_DAMAGED_PRODUCT = "Damaged Product"

INTENT_WRONG_ITEM = "Wrong Item"

INTENT_REPLACEMENT = "Replacement Request"

INTENT_CANCEL_ORDER = "Cancel Order"

INTENT_DELIVERY_DELAY = "Delivery Delay"

INTENT_PRODUCT_INFORMATION = "Product Information"

INTENT_GENERAL = "General Query"


SUPPORTED_INTENTS = [

    INTENT_ORDER_STATUS,

    INTENT_REFUND,

    INTENT_DAMAGED_PRODUCT,

    INTENT_WRONG_ITEM,

    INTENT_REPLACEMENT,

    INTENT_CANCEL_ORDER,

    INTENT_DELIVERY_DELAY,

    INTENT_PRODUCT_INFORMATION,

    INTENT_GENERAL

]


# ==========================================================
# Decision Types
# ==========================================================

DECISION_RESOLVE = "resolve"

DECISION_ESCALATE = "escalate"

DECISION_CLARIFY = "clarify"


SUPPORTED_DECISIONS = [

    DECISION_RESOLVE,

    DECISION_ESCALATE,

    DECISION_CLARIFY

]


# ==========================================================
# Feedback Rating
# ==========================================================

FEEDBACK_YES = "yes"

FEEDBACK_NO = "no"


# ==========================================================
# Order Status
# ==========================================================

ORDER_PENDING = "Pending"

ORDER_CONFIRMED = "Confirmed"

ORDER_PACKED = "Packed"

ORDER_SHIPPED = "Shipped"

ORDER_IN_TRANSIT = "In Transit"

ORDER_OUT_FOR_DELIVERY = "Out for Delivery"

ORDER_DELIVERED = "Delivered"

ORDER_CANCELLED = "Cancelled"

ORDER_RETURNED = "Returned"


# ==========================================================
# Escalation Reasons
# ==========================================================

ESCALATION_REFUND = "Refund Approval Required"

ESCALATION_POLICY = "Policy Exception"

ESCALATION_HIGH_VALUE = "High Value Order"

ESCALATION_CUSTOMER_REQUEST = "Customer Requested Human Agent"

ESCALATION_UNKNOWN = "Low Confidence"


# ==========================================================
# Recommendation Categories
# ==========================================================

CATEGORY_DAMAGED = "Damaged Product"

CATEGORY_REFUND = "Refund"

CATEGORY_REPLACEMENT = "Replacement"

CATEGORY_DELIVERY = "Delivery"

CATEGORY_STATUS = "Order Status"


# ==========================================================
# Confidence Thresholds
# ==========================================================

HIGH_CONFIDENCE = 0.90

MEDIUM_CONFIDENCE = 0.75

LOW_CONFIDENCE = 0.50


# ==========================================================
# Learning
# ==========================================================

MIN_FEEDBACK_FOR_RECOMMENDATION = 10

MIN_COMMON_TREND = 5


# ==========================================================
# Agent Names
# ==========================================================

INTENT_AGENT = "Intent & Context Agent"

DECISION_AGENT = "Decision Agent"

RESPONSE_AGENT = "Response Agent"

FEEDBACK_AGENT = "Feedback Agent"

LEARNING_AGENT = "Learning Agent"


# ==========================================================
# MCP Services
# ==========================================================

ORDER_MCP = "Order MCP"

POLICY_MCP = "Policy MCP"

MEMORY_MCP = "Memory MCP"


# ==========================================================
# FAISS
# ==========================================================

DEFAULT_TOP_K = 5


# ==========================================================
# Response Messages
# ==========================================================

DEFAULT_ERROR_MESSAGE = (
    "Sorry, something went wrong while processing "
    "your request."
)

ORDER_NOT_FOUND = (
    "Order ID not found."
)

CUSTOMER_NOT_FOUND = (
    "Customer ID not found."
)

ESCALATION_MESSAGE = (
    "Your request has been escalated to a support specialist."
)

THANK_YOU_FEEDBACK = (
    "Thank you for your valuable feedback."
)

LEARNING_UPDATED = (
    "Learning memory updated successfully."
)


# ==========================================================
# Streamlit Pages
# ==========================================================

PAGE_CUSTOMER_SUPPORT = "Customer Support"

PAGE_CUSTOMER_HISTORY = "Customer History"

PAGE_LEARNING = "Learning Dashboard"

PAGE_GLOBAL_LEARNING = "Global Learning"

PAGE_POLICY_SEARCH = "Policy Search"

PAGE_ARCHITECTURE = "Architecture"


# ==========================================================
# Log Events
# ==========================================================

EVENT_INTENT = "Intent Detection"

EVENT_CONTEXT = "Context Building"

EVENT_DECISION = "Decision"

EVENT_RESPONSE = "Response"

EVENT_FEEDBACK = "Feedback"

EVENT_LEARNING = "Learning"

EVENT_RECOMMENDATION = "Recommendation"
