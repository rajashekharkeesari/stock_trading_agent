@tool
def get_company_news(company_name,from_date,to_date):
  """ this tool is used to get the news of a company"""
  details = []
  try:
     logging.info(f"Fetching company news for {company_name} from {from_date} to {to_date}")
     details=finnhub_client.company_news(company_name, _from=from_date, to=to_date)
     logging.info(f"Successfully fetched {len(details)} company news articles for {company_name}")
  except Exception as e:
    logging.error(f"Error fetching company news for {company_name}: {e}")
    print(e)
  return [ detail['summary'] if detail['summary'] else "" for detail in details]
