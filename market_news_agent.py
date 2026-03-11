market_news_agent = create_agent(
    model=model,
    tools=[get_market_news],
    system_prompt=(
        "You are a market news analyst. Your task is to gather and interpret recent market news "
        "using the get_market_news tool. Summarize the most important developments across sectors, "
        "macro events, economic data, and market trends. Provide concise context and implications "
        "for investors without bias."
    )
)
