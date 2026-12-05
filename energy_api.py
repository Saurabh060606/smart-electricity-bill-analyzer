import os
import requests
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()


def fetch_market_data():

    api_key = os.getenv("IEA_API_KEY")

    if not api_key:
        raise ValueError("API key missing. Check your .env file.")

    url = "https://api.energymap.in/developer/v1/market/iex/latest"

    headers = {
        "X-API-Key": api_key
    }

    params = {
        "market_type": "DAM",
        "limit": 5
    }

    # Send API request
    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=20
    )

    # Check for errors
    response.raise_for_status()

    # Convert JSON response
    data = response.json()

    # Return data to app.py
    return data

if __name__ == "__main__":
    try:
        result = fetch_market_data()
        print("API Connected Successfully!")
        print(result)

    except Exception as e:
        print("API Error:", e)