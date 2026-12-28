import requests
import re

class Keywords:
    def GetKeywords(self, url):
        response = requests.get(url)
        if response.status_code == 200:
            tags_regex = r'<meta[^>]*?keywords[^>]*?content="(.*?)"'
            tags_match = re.search(tags_regex, response.text)
            
            if tags_match:
                tags_string = tags_match.group(1)
                tags = tags_string.split(',')
                return tags
            else:
                print("Nie znaleziono tagów na stronie.")
                return None
        else:
            print("Nie udało się pobrać zawartości strony.")
            return None

# Przykładowe użycie dla filmu na YouTube
# url = 'https://www.youtube.com/watch?v=UbYQErtM9Zk'
# key = Keywords()
# keywords = key.GetKeywords(url)