
from app.state import ResearchState


def collect_information(state: ResearchState):
    print("\n[Node 1] Collecting information...")

    topic = state["topic"]

    collected_data = (
        f"Research information collected about {topic}. "
        f"This includes industry applications, "
        f"benefits, challenges and future trends."
    )

    return {
        "collected_data": collected_data
    }


def analyse_information(state: ResearchState):
    print("\n[Node 2] Analysing information...")

    data = state["collected_data"]

    analysis = (
        f"Analysis completed based on: {data}. "
        f"The research indicates several important "
        f"opportunities and implementation challenges."
    )

    return {
        "analysis": analysis
    }


def generate_report(state: ResearchState):
    print("\n[Node 3] Generating report...")

    analysis = state["analysis"]

    report = (
        "RESEARCH REPORT\n\n"
        f"Topic: {state['topic']}\n\n"
        f"Findings: {analysis}\n\n"
        "Conclusion: Further research and practical "
        "implementation can help validate these findings."
    )

    return {
        "report": report
    }
