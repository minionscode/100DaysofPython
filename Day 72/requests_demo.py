import requests
from requests.exceptions import RequestException

try:
    url = "https://example.com"
    response = requests.get(
        url, 
        timeout=5  # Prevents hanging
    )
    response.raise_for_status()  # Raises exception for bad status
    data = response.json()
    print(data)
    # Process your data here
except RequestException as e:
    print(f"Error occurred: {e}")