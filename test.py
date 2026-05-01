import time
import requests

def call_api_with_retries(api_url, payload, max_retries=5, delay=5):
    for attempt in range(max_retries):
        try:
            response = requests.post(api_url, json=payload)
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 429:  # Too many requests
                print(f"Rate limited. Retrying in {delay} seconds...")
                time.sleep(delay)
            else:
                print(f"Error {response.status_code}: {response.text}")
                break
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            time.sleep(delay)
    return None

api_url = "https://api.huggingface.co/models/<your-model>"
payload = {"inputs": "Hello, how are you?"}

result = call_api_with_retries(api_url, payload)
print(result)
