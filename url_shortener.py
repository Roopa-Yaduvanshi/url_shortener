import requests

def shorten_url(long_url):
    api_url = "https://tinyurl.com/api-create.php"
    response = requests.get(api_url, params={"url": long_url})

    if response.status_code == 200:
        return response.text
    else:
        return None
