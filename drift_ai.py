import requests

API_KEY = "sk-RLG093q5hDhcphoFr1BwsA"

import pandas as pd
import matplotlib.pyplot as plt
ref = pd.read_csv("data/reference_data.csv")
cur = pd.read_csv("data/current_data.csv")

reference_salary = ref["Salary"].mean()
current_salary = cur["Salary"].mean()
print("Reference Average Salary:", reference_salary)
print("Current Average Salary:", current_salary)
drift_percent = (
    (current_salary - reference_salary)
    / reference_salary
) * 100

print("Drift Percentage:", round(drift_percent, 2), "%")
url = "https://apidev.navigatelabsai.com/chat/completions"

headers = {
    "Content-Type": "application/json",
    "x-litellm-api-key": API_KEY
}

prompt = f"""
Reference Average Salary = {reference_salary}
Current Average Salary = {current_salary}

Analyze the drift percentage.
Explain whether reality drift exists.
Give business impact.
Give future risk.
Give recommendations.
Provide a final conclusion.
"""

data = {
    "model": "gemini-2.5-flash",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ]
}

response = requests.post(url, headers=headers, json=data)

print(response.json()["choices"][0]["message"]["content"])
# Graph

plt.figure(figsize=(8,5))

plt.bar(
    ["Reference", "Current"],
    [reference_salary, current_salary],
    color=["purple", "pink"]
)

plt.title("AI Reality Drift Detection System")
plt.ylabel("Average Salary")
plt.xlabel("Dataset")
plt.grid(axis="y", linestyle="--")

plt.show()