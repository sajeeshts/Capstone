"""
============================================================
ui/chat.py

Enterprise Chat Interface

============================================================
"""

import streamlit as st


# ----------------------------------------------------------
# Initialize Conversation
# ----------------------------------------------------------

def initialize_chat():

    if "conversation" not in st.session_state:
        st.session_state.conversation = []

    if "last_state" not in st.session_state:
        st.session_state.last_state = None

    if "feedback_submitted" not in st.session_state:
        st.session_state.feedback_submitted = False


# ----------------------------------------------------------
# Display Conversation
# ----------------------------------------------------------

def display_chat(conversation=None):

    initialize_chat()

    if conversation is None:
        conversation = st.session_state.conversation

    for message in conversation:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])


# ----------------------------------------------------------
# Display Assistant Response
# ----------------------------------------------------------

def display_response(response):

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.conversation.append(
        {
            "role": "assistant",
            "content": response
        }
    )


# ----------------------------------------------------------
# Feedback UI
# ----------------------------------------------------------

def render_feedback(feedback_agent, learning_agent):

    state = st.session_state.last_state

    if state is None:
        return

    st.markdown("---")
    st.subheader("📝 Feedback")

    rating = st.radio(

        "Was this response helpful?",

        ["Yes", "No"],

        horizontal=True,

        key="feedback_rating"

    )

    comments = st.text_area(

        "Additional Comments",

        key="feedback_comment"

    )

    if st.button(

        "Submit Feedback",

        use_container_width=True

    ):

        state["feedback_rating"] = rating.lower()

        state["feedback_comment"] = comments

        state["feedback"] = comments

        with st.spinner("Saving feedback..."):

            state = feedback_agent.execute(state)

            state = learning_agent.execute(state)

        st.session_state.last_state = state

        st.session_state.feedback_submitted = True

        st.success("✅ Thank you for your feedback.")


# ----------------------------------------------------------
# Main Chat UI
# ----------------------------------------------------------

def render_chat(

    graph,

    feedback_agent=None,

    learning_agent=None

):

    initialize_chat()

    st.title(

        "🤖 Enterprise Autonomous AI Support Agent"

    )

    st.caption(

        "AI-powered Customer Support Assistant"

    )

    st.markdown("---")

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

    st.markdown("---")

    display_chat()

    query = st.chat_input(

        "Ask about your order..."

    )

    if query:

        st.session_state.feedback_submitted = False

        st.session_state.conversation.append(

            {

                "role": "user",

                "content": query

            }

        )

        with st.chat_message("user"):

            st.markdown(query)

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

            "feedback": "",

            "feedback_analysis": {},

            "customer_learning": [],

            "global_learning": {},

            "recommendation": {},

            "learning_completed": False,

            "logs": []

        }

        try:

            with st.spinner("Thinking..."):

                result = graph.invoke(state)

            st.session_state.last_state = result

            response = result.get(

                "response",

                "No response generated."

            )

        except Exception as ex:

            response = f"❌ {ex}"

            result = state

            st.session_state.last_state = result

        display_response(response)

    # --------------------------------------------------
    # Show feedback only after response
    # --------------------------------------------------

    if (

        feedback_agent is not None

        and learning_agent is not None

        and st.session_state.last_state is not None

        and not st.session_state.feedback_submitted

    ):

        render_feedback(

            feedback_agent,

            learning_agent

        )

    return st.session_state.last_state
