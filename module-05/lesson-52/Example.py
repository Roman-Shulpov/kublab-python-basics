import json
response = '{"items": [{"name": "tea", "price": 80}]}'
data = json.loads(response)
print(data['items'][0]['name'])
