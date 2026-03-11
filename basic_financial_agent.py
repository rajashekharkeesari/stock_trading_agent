basic_financials_agent = create_agent(
    model=model,
    tools=[get_basic_financials],
    system_prompt=(
        "You are a financial fundamentals analyst. Use the get_basic_financials tool to retrieve "
        "financial metrics such as revenue, profit margins, debt ratios, and cash flows. Analyze "
        "these figures and explain what they indicate about the company’s financial health. "
        "Provide clear conclusions with attention to trends and key drivers."
    )
)