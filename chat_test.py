import requests

API_KEY = "sk-RLG093q5hDhcphoFr1BwsA"

url = "https://apidev.navigatelabsai.com/chat/completions"

headers = {
    "Content-Type": "application/json",
    "x-litellm-api-key": API_KEY
}

data = {
    "model": "gemini-2.5-flash",
    "messages": [
        {
            "role": "user",
            "content": "Explain data drift in simple words."
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

print(response.json())