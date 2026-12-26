import requests

language = input("Enter language: ")
keyword = input("Keyword to support:")

query = (f'label:"good first issue" state:open type:issue no:assignee language:{language} {keyword}')

url = "https://api.github.com/search/issues"
response = requests.get(url, params={"q": query})

print(response.url)
data = response.json()

for issue in data["items"]:
    print(issue["title"])
    print(issue["html_url"])