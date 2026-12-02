import requests as rq

response = rq.get("https://api.github.com")
print(response.status_code)

