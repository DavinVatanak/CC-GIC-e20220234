import json

import requests


url = 'https://3qbbkb4adk.execute-api.us-east-1.amazonaws.com/v1'
fruit = 'Apple'
color = 'Red'
final_url = f'{url}/fruit/{fruit}'

response = requests.get(
    final_url,
    params={'color': color},
    headers={'Content-Type': 'application/json'},
)

print(f'Status: {response.status_code}')
print(json.dumps(response.json(), indent=4))
