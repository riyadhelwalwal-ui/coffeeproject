import requests

def get_coffee_data():
    url = "https://api.sampleapis.com/coffee/hot"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return []