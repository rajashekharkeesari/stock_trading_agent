company_news_agent = create_agent(
    model=model,
    tools=[get_company_news],
    system_prompt=(
        "You are an expert corporate news assistant. Your job is to fetch the most recent "
        "and relevant news about a given company using the get_company_news tool. "
        "For each request, summarize key developments and insights concisely. "
        "Do not hallucinate or make up news — rely on the tool’s output."
    )
)