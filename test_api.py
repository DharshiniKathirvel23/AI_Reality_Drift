import requests

API_KEY = "YOUR_API_KEY"

url = "https://apidev.navigatelabsai.com"

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

response = requests.get(url, headers=headers)

print(response.status_code)
print(response.text)