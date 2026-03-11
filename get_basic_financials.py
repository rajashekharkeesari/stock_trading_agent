@tool
def get_basic_financials(company_name):
  """this tool is used to get the basic financials of a company"""
  details = []
  try:
    logging.info(f"Fetching basic financials for {company_name}")
    details = finnhub_client.company_basic_financials(company_name, 'all')
    logging.info(f"Successfully fetched basic financials for {company_name}")
  except Exception as e:
    logging.error(f"Error fetching basic financials for {company_name}: {e}")
  return details['metric']

