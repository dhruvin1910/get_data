import os
import requests
from dotenv import load_dotenv

def fetch_products_from_rapidapi(query: str):
    try:
        url = os.getenv("url")

        headers = {
            "X-RapidAPI-Key": os.getenv("X-RapidAPI-Key"),
            "X-RapidAPI-Host": os.getenv("X-RapidAPI-Host")
        }

        params = {
            "query": query,
            "page": "1",
            "country": "US",
            "sort_by": "RELEVANCE",
            "product_condition": "ALL",
            "is_prime": "false",
            "deals_and_discounts": "NONE"
        }

        response = requests.get(url, headers=headers, params=params)

        response.raise_for_status()

        data = response.json()

        return data["data"]["products"]

    except requests.exceptions.RequestException as e:
        raise Exception(f"API request failed: {str(e)}")
     
    