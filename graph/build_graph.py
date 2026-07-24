from langgraph.graph import StateGraph, END
from graph.state import ResearchState
from graph.nodes import node_research, node_analyst, node_writer

MAX_TRIES = 3


def should_continue(state: ResearchState) -> str:
    """
    Conditional edge: decides whether to loop back to research
    or move forward to writing the report.
    """
    if state["sufficient_information"]:
        return "writer"
    if state["search_try"] >= MAX_TRIES:
        print("[Graph] Max tries reached, moving to writer anyway")
        return "writer"
    return "research"


def build_graph():
    graph = StateGraph(ResearchState)

    graph.add_node("research", node_research)
    graph.add_node("analyst", node_analyst)
    graph.add_node("writer", node_writer)

    graph.set_entry_point("research")

    graph.add_edge("research", "analyst")
    graph.add_conditional_edges(
        "analyst",
        should_continue,
        {"research": "research", "writer": "writer"}
    )
    graph.add_edge("writer", END)

    return graph.compile()