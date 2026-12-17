import requests

API_KEY = "sk-RLG093q5hDhcphoFr1BwsA"

url = "https://apidev.navigatelabsai.com/v1/models"

headers = {
    "accept": "application/json",
    "x-litellm-api-key": API_KEY
}

response = requests.get(url, headers=headers)

print(response.json())