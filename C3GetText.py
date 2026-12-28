import requests

class GetText:
    def __init__(self, website_url):
        response = requests.get(url=website_url)
        website_code = response.text
        with open("content/file.txt", 'w', encoding="utf-8") as t:
            t.write(website_code)