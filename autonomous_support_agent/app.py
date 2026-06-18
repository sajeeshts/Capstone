"""
==============================================================
Enterprise Autonomous AI Support Agent

Main Application

Responsibilities

1. Streamlit UI
2. Initialize all components
3. Build LangGraph
4. Execute workflow
5. Display results

==============================================================
"""

import traceback

import streamlit as st
from dotenv import load_dotenv

# -------------------------------------------------------
# Configuration
# -------------------------------------------------------

from config.settings import (
    APP_TITLE,
    APP_ICON,
    PAGE_LAYOUT,
)

from config.logging_config import logger

# -------------------------------------------------------
# Graph
# -------------------------------------------------------

from graph.graph_builder import build_graph

# -------------------------------------------------------
# Bootstrap
# -------------------------------------------------------

from deployment.bootstrap import Bootstrap

# -------------------------------------------------------
# UI
# -------------------------------------------------------

from ui.sidebar import render_sidebar
from ui.dashboard import render_dashboard
from ui.chat import (
    display_chat,
)

from ui.feedback import render_feedback

# -------------------------------------------------------
# Load Environment
# -------------------------------------------------------

load_dotenv()

# -------------------------------------------------------
# Streamlit Configuration
# -------------------------------------------------------

st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout=PAGE_LAYOUT,
)

# -------------------------------------------------------
# Session State
# -------------------------------------------------------

if "initialized" not in st.session_state:
    st.session_state.initialized = False

if "graph" not in st.session_state:
    st.session_state.graph = None

if "dependencies" not in st.session_state:
    st.session_state.dependencies = None

if "conversation" not in st.session_state:
    st.session_state.conversation = []

if "last_state" not in st.session_state:
    st.session_state.last_state = None

# -------------------------------------------------------
# Bootstrap
# -------------------------------------------------------

if not st.session_state.initialized:

    try:

        logger.info("Bootstrapping application")

        bootstrap = Bootstrap()

        dependencies = bootstrap.initialize()

        graph = build_graph(dependencies)

        st.session_state.dependencies = dependencies

        st.session_state.graph = graph

        st.session_state.initialized = True

        logger.info("Application initialized successfully")

    except Exception as ex:

        st.error("Application failed to initialize.")

        st.exception(ex)

        logger.exception(traceback.format_exc())

        st.stop()

# -------------------------------------------------------
# Sidebar
# -------------------------------------------------------

render_sidebar()

# -------------------------------------------------------
# Title
# -------------------------------------------------------

st.title("🤖 Enterprise Autonomous AI Support Agent")

st.caption(
    "AI-powered customer support with autonomous reasoning and feedback learning."
)

st.divider()

# -------------------------------------------------------
# Customer Details
# -------------------------------------------------------

col1, col2 = st.columns(2)

with col1:

    customer_id = st.text_input(

        "Customer ID",

        value="CUST100"

    )

with col2:

    order_id = st.text_input(

        "Order ID",

        value="ORD1001"

    )

logger.info(

    f"Customer={customer_id} Order={order_id}"

)

st.divider()

# -------------------------------------------------------
# Conversation
# -------------------------------------------------------

st.subheader("Conversation")

display_chat()

# -------------------------------------------------------
# Chat Input
# -------------------------------------------------------

query = st.chat_input(

    "Ask anything about your order..."

)

# -------------------------------------------------------
# Execute Workflow
# -------------------------------------------------------

if query:

    # ---------------------------------------------
    # Show User Message
    # ---------------------------------------------

    st.session_state.conversation.append(

        {

            "role": "user",

            "content": query

        }

    )

    with st.chat_message("user"):

        st.markdown(query)

    # ---------------------------------------------
    # Initial LangGraph State
    # ---------------------------------------------

    state = {

        "customer_id": customer_id,

        "order_id": order_id,

        "query": query,

        "intent": "",

        "intent_confidence": 0.0,

        "context": {},

        "decision": "",

        "decision_reason": "",

        "response": "",

        "confidence": 0.0,

        "escalation_reason": "",

        "feedback_rating": "",

        "feedback_comment": "",

        "feedback_analysis": {},

        "customer_learning": [],

        "global_learning": {},

        "recommendation": {},

        "logs": []

    }

    # ---------------------------------------------
    # Invoke LangGraph
    # ---------------------------------------------

    try:

        with st.spinner("Thinking..."):

            result = st.session_state.graph.invoke(state)

        # Save latest workflow state
        st.session_state.last_state = result

        response = result.get(

            "response",

            "No response generated."

        )

    except Exception as ex:

        logger.exception(traceback.format_exc())

        result = state

        result["response"] = (

            "❌ Unable to process your request.\n\n"

            f"{ex}"

        )

        response = result["response"]

    # ---------------------------------------------
    # Display Assistant Response
    # ---------------------------------------------

    with st.chat_message("assistant"):

        st.markdown(response)

    st.session_state.conversation.append(

        {

            "role": "assistant",

            "content": response

        }

    )

# -------------------------------------------------------
# Workflow Details
# -------------------------------------------------------

if st.session_state.last_state is not None:

    state = st.session_state.last_state

    st.divider()

    st.subheader("Workflow Details")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(

            "Intent",

            state.get(

                "intent",

                "Unknown"

            )

        )

    with col2:

        st.metric(

            "Confidence",

            f"{state.get('confidence', 0.0):.2f}"

        )

    st.write(

        "**Decision**"

    )

    st.success(

        state.get(

            "decision",

            "Unknown"

        )

    )

    st.write(

        "**Reason**"

    )

    st.info(

        state.get(

            "decision_reason",

            "No reason available."

        )

    )

    # -------------------------------------------------------
    # Enterprise Context
    # -------------------------------------------------------

    with st.expander(

        "Enterprise Context",

        expanded=False

    ):

        st.json(

            state.get(

                "context",

                {}

            )

        )

    # -------------------------------------------------------
    # Learning Information
    # -------------------------------------------------------

    with st.expander(

        "Learning Information",

        expanded=False

    ):

        st.write(

            "**Customer Learning**"

        )

        st.json(

            state.get(

                "customer_learning",

                []

            )

        )

        st.write(

            "**Global Learning**"

        )

        st.json(

            state.get(

                "global_learning",

                {}

            )

        )

        st.write(

            "**Recommendation**"

        )

        st.json(

            state.get(

                "recommendation",

                {}

            )

        )

# -------------------------------------------------------
# Customer Feedback
# -------------------------------------------------------

# ==========================================================
# Customer Feedback
# ==========================================================

if st.session_state.get("last_state") is not None:

    st.markdown("---")

    feedback = render_feedback(
        st.session_state.last_state
    )

    if feedback is not None:

        feedback_rating, feedback_comment = feedback

        # Update LangGraph state
        st.session_state.last_state["feedback_rating"] = feedback_rating
        st.session_state.last_state["feedback_comment"] = feedback_comment

        # Save feedback into memory (optional)
        try:

            dependencies = st.session_state.get("dependencies")

            if dependencies:

                dependencies.memory_manager.save_feedback(
                    customer_id=st.session_state.last_state["customer_id"],
                    intent=st.session_state.last_state["intent"],
                    rating=feedback_rating,
                    comment=feedback_comment,
                )

                dependencies.learning_engine.learn(
                    customer_id=st.session_state.last_state["customer_id"],
                    state=st.session_state.last_state,
                    feedback={
                        "rating": feedback_rating,
                        "comment": feedback_comment,
                    },
                )

        except Exception as ex:

            st.warning(
                f"Feedback saved locally. Learning update failed: {ex}"
            )

# -------------------------------------------------------
# Debug Logs
# -------------------------------------------------------

if st.checkbox(

    "Show Debug Logs"

):

    st.subheader(

        "Execution Logs"

    )

    logs = st.session_state.last_state.get(

        "logs",

        []

    ) if st.session_state.last_state else []

    if logs:

        for log in logs:

            st.code(log)

    else:

        st.info(

            "No logs available."

        )

# -------------------------------------------------------
# Footer
# -------------------------------------------------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    st.caption(
        "Enterprise AI Support Agent"
    )

with col2:

    if st.session_state.last_state:

        st.caption(
            f"Intent: {st.session_state.last_state.get('intent', '-')}"
        )

with col3:

    if st.session_state.last_state:

        st.caption(
            f"Decision: {st.session_state.last_state.get('decision', '-')}"
        )

# -------------------------------------------------------
# Session Utilities
# -------------------------------------------------------

if "conversation" not in st.session_state:

    st.session_state.conversation = []

if "last_state" not in st.session_state:

    st.session_state.last_state = None

# -------------------------------------------------------
# Clear Conversation
# -------------------------------------------------------

st.divider()

if st.button(
    "🗑️ Clear Conversation",
    use_container_width=True
):

    st.session_state.conversation = []

    st.session_state.last_state = None

    st.rerun()
