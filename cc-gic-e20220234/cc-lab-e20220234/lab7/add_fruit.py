import json

import requests


url = 'https://3qbbkb4adk.execute-api.us-east-1.amazonaws.com/v1'
new_fruit = {
    'name': 'Grapes',
    'color': 'Green',
    'flavor': 'Sour',
}
final_url = f'{url}/fruit'

response = requests.post(
    final_url,
    json=new_fruit,
    headers={'Content-Type': 'application/json'},
)
print(json.dumps(response.json(), indent=4))

final_url = f'{url}/fruit/Grapes'
response = requests.get(
    final_url,
    params={'color': 'Green'},
    headers={'Content-Type': 'application/json'},
)
print(json.dumps(response.json(), indent=4))
