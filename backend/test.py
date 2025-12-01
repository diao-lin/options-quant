from massive import RESTClient
c = RESTClient(api_key="wKAanxYzOqmW6pHTMpHsqpzDCQV9pG5d")
print(list(c.list_options_contracts(underlying_symbol="AAPL"))[:3])
