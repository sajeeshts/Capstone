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

# -------------------------
# CSS Theme
# -------------------------
st.markdown("""
<style>

/* -------------------------------------------------
Main App
------------------------------------------------- */

.stApp {
    background: linear-gradient(to bottom, #F7FAFC, #EEF6FF);
}

/* -------------------------------------------------
Main Container
------------------------------------------------- */

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

/* -------------------------------------------------
Sidebar
------------------------------------------------- */

[data-testid="stSidebar"] {
    background: #E8F2FC;
    border-right: 1px solid #D0DCE8;
}

/* Sidebar headings */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #0F4C81;
}

/* -------------------------------------------------
Buttons
------------------------------------------------- */

.stButton button {
    border-radius: 10px;
    border: 1px solid #2E86DE;
    background-color: white;
    color: #2E86DE;
    font-weight: 600;
    transition: 0.3s;
}

.stButton button:hover {
    background-color: #2E86DE;
    color: white;
}

/* -------------------------------------------------
Text Inputs
------------------------------------------------- */

.stTextInput input {
    border-radius: 8px;
}
/* Editable text input */
div[data-baseweb="input"] {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

div[data-baseweb="input"] input {
    background-color: #FFFFFF !important;
    color: #1F2937 !important;
    caret-color: #2563EB !important;
}

div[data-baseweb="input"]:focus-within {
    border: 2px solid #2563EB !important;
    box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.15);
}
            
/* Outer container */
div[data-testid="stTextArea"]{
    background: transparent !important;
}

/* BaseWeb textarea wrapper */
div[data-testid="stTextArea"] div[data-baseweb="textarea"]{
    background: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}

/* Actual editable area */
div[data-testid="stTextArea"] textarea{
    background: #FFFFFF !important;
    color: #1F2937 !important;
    border: none !important;
    box-shadow: none !important;
}

/* Placeholder */
div[data-testid="stTextArea"] textarea::placeholder{
    color: #94A3B8 !important;
}

/* Focus */
div[data-testid="stTextArea"] div[data-baseweb="textarea"]:focus-within{
    border: 2px solid #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.15) !important;
}

/* Metric label (Intent, Confidence) */
[data-testid="stMetricLabel"] {
    font-size: 16px !important;
    font-weight: 600 !important;
    color: #475569 !important;
}

/* Metric value () */
[data-testid="stMetricValue"] {
    font-size: 20px !important;
    font-weight: 600 !important;
    color: #1F2937 !important;
}

/* Optional: Reduce spacing */
[data-testid="metric-container"] {
    padding: 10px 12px !important;
}
/* -------------------------------------------------
Chat Messages
------------------------------------------------- */

[data-testid="stChatMessage"] {
    border-radius: 12px;
    padding: 12px;
    margin-bottom: 8px;
    border: 1px solid #E2E8F0;
}

/* -------------------------------------------------
Metrics
------------------------------------------------- */

[data-testid="metric-container"] {
    background: white;
    border-radius: 10px;
    border: 1px solid #E5E7EB;
    padding: 10px;
}

/* -------------------------------------------------
Expanders
------------------------------------------------- */

.streamlit-expanderHeader {
    font-weight: bold;
}

/* -------------------------------------------------
Footer
------------------------------------------------- */

.footer {
    text-align:center;
    color:#6B7280;
    font-size:13px;
    margin-top:40px;
}

</style>
""", unsafe_allow_html=True)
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

st.markdown("""
<style>

.app-header{
    padding-top:8px;
    padding-bottom:8px;
}

.app-header h3{
    color:#0F4C81;
    font-size:25px;
    font-weight:700;
    margin:0;
    line-height:1.25;
}

.app-header p{
    color:#5A6B7A;
    font-size:15px;
    margin:6px 0 0 0;
}

</style>

<div class="app-header">

<h3>🤖 Enterprise Autonomous AI Support Agent</h3>

<p>
AI-powered customer support with autonomous reasoning, retrieval, memory and continuous feedback learning.
</p>

</div>

<hr style="margin-top:12px;margin-bottom:18px;border:1px solid #D8E3EC;">

""", unsafe_allow_html=True)

# -------------------------------------------------------
# Customer Details
# -------------------------------------------------------

with st.container():

    st.markdown("""
<h3 style="
    font-size:20px;
    color:#2D3748;
    font-weight:600;
    margin-bottom:15px;
">
📋 Customer Details
</h3>
""", unsafe_allow_html=True)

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

# --------------------------------------------------
# Session Controls
# --------------------------------------------------

# Session Controls

# -------------------------------------------------------
# Conversation Header
# -------------------------------------------------------

col1, col2 = st.columns([9, 1])

with col1:
    with col1:
        st.markdown("""
    <h3 style="
        font-size:20px;
        font-weight:600;
        color:#1F2937;
        margin:0;
        padding:0;
    ">
    💬 Conversation
    </h3>
    """, unsafe_allow_html=True)

with col2:
    if st.button("♻ Reset", use_container_width=True):
        st.session_state.clear()
        st.success("Session reset.")
        st.rerun()


# -------------------------------------------------------
# Conversation
# -------------------------------------------------------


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


# ==========================================================
# Customer Feedback
# ==========================================================

if st.session_state.get("last_state") is not None:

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
# Workflow Details
# -------------------------------------------------------

if st.session_state.last_state is not None:

    state = st.session_state.last_state

    st.divider()

    st.markdown("""
    <h3 style="
        font-size:20px;
        font-weight:600;
        color:#1F2937;
        margin:0;
        padding:0;
    ">
    📊 Workflow Details
    </h3>
    """, unsafe_allow_html=True)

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
