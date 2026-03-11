# Build graphs
workflow = StateGraph(state)

# Node: handle agent1 - Company News
def agent1_node(state):
    news_summaries = get_company_news.invoke({
        'company_name': state['company_name'],
        'from_date': state['from_date'],
        'to_date': state['to_date']
    })
    ai_message = AIMessage(content=f"Fetched company news for {state['company_name']}.")
    return {
        "company_news": news_summaries,
        "messages": state.get("messages", []) + [ai_message]
    }

# Node: handle agent2 - Market News
def agent2_node(state):
    market_news_summaries = get_market_news.invoke({})
    ai_message = AIMessage(content="Fetched general market news.")
    return {
        "market_news": market_news_summaries,
        "messages": state.get("messages", []) + [ai_message]
    }

# Node: handle agent3 - Basic Financials
def agent3_node(state):
    financials = get_basic_financials.invoke({'company_name': state['company_name']})
    ai_message = AIMessage(content=f"Fetched basic financials for {state['company_name']}.")
    return {
        "basic_financials": financials,
        "messages": state.get("messages", []) + [ai_message]
    }

# Node: handle agent4 - Sentiment Analysis
def agent4_node(state):
    sentiment_results = sentiment.invoke({'searchable': state['company_name']})
    ai_message = AIMessage(content=f"Performed sentiment analysis for {state['company_name']}.")
    return {
        "sentiment": sentiment_results,
        "messages": state.get("messages", []) + [ai_message]
    }