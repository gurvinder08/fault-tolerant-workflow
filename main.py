
from app.graph import build_research_graph


def main():

    # Build the workflow
    graph = build_research_graph()

    # Initial state
    initial_state = {
        "topic": "Applications of Generative AI",
        "collected_data": "",
        "analysis": "",
        "report": ""
    }

    print("Starting Research Workflow...")

    # Execute workflow
    result = graph.invoke(initial_state)

    print("\n========== FINAL REPORT ==========\n")
    print(result["report"])

    print("\nWorkflow completed successfully!")


if __name__ == "__main__":
    main()
