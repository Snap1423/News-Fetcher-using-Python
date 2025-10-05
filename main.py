import requests 

query = input("What type of news are you interested in today?") # Enter the type of news you want to search
api = "" # Enter your api key. 

url = f"" # Put the URL from newsapi website 
print(url)

c = requests.get(url) 

data = c.json()

articles = data["articles"] 

for index, article in enumerate(articles):
    print(index + 1, article["title"], article["url"]) # Provides the article as well as the link to read more about it.
    print("\n-------------------------------------\n")
