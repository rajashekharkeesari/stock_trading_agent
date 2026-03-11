@tool
def get_market_news():
  """this tool is used to get the news of the market"""
  details = []
  try:
    logging.info("Fetching general market news")
    details = finnhub_client.general_news('general', min_id=0)
    logging.info(f"Successfully fetched {len(details)} general market news articles")
  except Exception as e:
    logging.error(f"Error fetching general market news: {e}")
  return [ detail['summary'] if detail['summary'] else "" for detail in details]
