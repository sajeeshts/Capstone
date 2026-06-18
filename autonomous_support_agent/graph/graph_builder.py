"""
============================================================
graph/graph_builder.py

Build LangGraph Workflow
============================================================
"""

from langgraph.graph import StateGraph, END

from graph.state import SupportState


def build_graph(dependencies):
    """
    Build and compile the LangGraph workflow.
    """

    workflow = StateGraph(SupportState)

    # ---------------------------------------------------
    # Register Nodes
    # ---------------------------------------------------

    workflow.add_node(
        "intent_context",
        dependencies.intent_agent.execute
    )

    workflow.add_node(
        "decision",
        dependencies.decision_agent.execute
    )

    workflow.add_node(
        "response",
        dependencies.response_agent.execute
    )

    workflow.add_node(
        "feedback",
        dependencies.feedback_agent.execute
    )

    workflow.add_node(
        "learning",
        dependencies.learning_agent.execute
    )

    # ---------------------------------------------------
    # Entry Point
    # ---------------------------------------------------

    workflow.set_entry_point("intent_context")

    # ---------------------------------------------------
    # Workflow
    # ---------------------------------------------------

    workflow.add_edge(
        "intent_context",
        "decision"
    )

    workflow.add_edge(
        "decision",
        "response"
    )

    workflow.add_edge(
        "response",
        "feedback"
    )

    workflow.add_edge(
        "feedback",
        "learning"
    )

    workflow.add_edge(
        "learning",
        END
    )

    # ---------------------------------------------------
    # Compile Graph
    # ---------------------------------------------------

    return workflow.compile()
