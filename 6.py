import requests
import json

r = requests.get('https://jsonplaceholder.typicode.com/posts')

data = r.json()

print(json.dumps(data[:5], indent=2))