
import os
import requests

API_KEY = os.getenv("RAILWAY_API_KEY")

def fetch_train_data(train_number):
    if not API_KEY:
        raise ValueError("Railway API key is not configured")

    url = f"https://YOUR_PROVIDER_ENDPOINT/{train_number}"

    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=20
    )

    response.raise_for_status()
    return response.json()
