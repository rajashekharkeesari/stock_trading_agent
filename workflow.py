

workflow = StateGraph(state)

# Add nodes to the workflow
workflow.add_node("agent1", agent1_node)
workflow.add_node("agent2", agent2_node)
workflow.add_node("agent3", agent3_node)
workflow.add_node("agent4", agent4_node)

# Define execution flow by adding edges
workflow.add_edge(START, "agent1")
workflow.add_edge("agent1", "agent2")
workflow.add_edge("agent2", "agent3")
workflow.add_edge("agent3", "agent4")
workflow.add_edge("agent4", END)

compiled_workflow = workflow.compile()

result_state = compiled_workflow.invoke({
    "messages": [{"role": "user", "content": "Run tasks with agents"}],
    "company_name": "TSLA",
    "from_date": "2025-12-25",
    "to_date": "2025-12-28",

})