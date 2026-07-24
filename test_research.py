from graph.state import ResearchState
from graph.nodes import node_research, node_analyst

# Initial state, as if the user just asked the question
initial_state: ResearchState = {
    "user_question": "What are the best AI technologies for automation in 2026",
    "search_results": [],
    "search_try": 0,
    "analysis": "",
    "sufficient_information": False,
    "subjects_missing": [],
    "summary_information": ""
}

# Step 1: run the Research node
research_output = node_research(initial_state)

# Merge output into the state manually (this is what LangGraph will do automatically later)
state_after_research = {
    **initial_state,
    "search_results": initial_state["search_results"] + research_output["search_results"],
    "search_try": research_output["search_try"]
}

print("\n--- RESEARCH DONE ---")
print(f"Results found: {len(state_after_research['search_results'])}")

# Step 2: run the Analyst node
analyst_output = node_analyst(state_after_research)

print("\n--- ANALYST RESULT ---")
print(f"Sufficient information: {analyst_output['sufficient_information']}")
print(f"Subjects missing: {analyst_output['subjects_missing']}")
print(f"\nAnalysis text:\n{analyst_output['analysis']}")

