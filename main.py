from graph.build_graph import build_graph

app = build_graph()

initial_state = {
    "user_question": "What are the best AI technologies for automation in 2026",
    "search_results": [],
    "search_try": 0,
    "analysis": "",
    "sufficient_information": False,
    "subjects_missing": [],
    "summary_information": ""
}

final_state = app.invoke(initial_state)

print("\n\n=== FINAL REPORT ===\n")
print(final_state["summary_information"])

with open("output/report.md", "w", encoding="utf-8") as f:
    f.write(final_state["summary_information"])

print("\n[Saved to output/report.md]")