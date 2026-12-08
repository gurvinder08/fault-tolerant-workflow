from langgraph.graph import StateGraph, START, END

from app.state import ResearchState

from app.nodes import (
    collect_information,
    analyse_information,
    generate_report
)


def build_research_graph():

    # Create the workflow
    workflow = StateGraph(ResearchState)

    # Register nodes
    workflow.add_node(
        "collect",
        collect_information
    )

    workflow.add_node(
        "analyse",
        analyse_information
    )

    workflow.add_node(
        "generate",
        generate_report
    )

    # Define execution order
    workflow.add_edge(START, "collect")
    workflow.add_edge("collect", "analyse")
    workflow.add_edge("analyse", "generate")
    workflow.add_edge("generate", END)

    # Compile the graph
    return workflow.compile()
