@tool
def sentiment(searchable):
  """this tool is used to get the sentiment of a company"""
  url = "https://api.twexapi.io/twitter/advanced_search"
  result=[]
  payload = {
    "searchTerms": [searchable],
    "maxItems": 10,
    "sortBy": "Latest"
  }
  headers = {
    "Authorization": "Bearer twitterx_c2071bcbae68580179d79638cc2e0de9dd7d3f7dad9e1481",
    "Content-Type": "application/json"
  }

  response = requests.post(url, json=payload, headers=headers)
  output = response.json()
  for doc in output['data']:
    result.append(doc['text'])
  return result
