import requests

language = input("Enter language: ")
keyword = input("Keyword to support:")

query = (f'label:"good first issue" state:open type:issue no:assignee language:{language} {keyword}')

url = "https://api.github.com/search/issues"
params = {
    "q": query,
    "sort" : "updated",
    "per_page": 10
}
try:
    response = requests.get(url, params=params, timeout=10)
except requests.exceptions.RequestException:
    print("Connect nahi ho paaya. Internet check karo.")
    raise SystemExit

print(response.url)
data = response.json()
 
if not data["items"]:
    print("Empty: No data present")
else:
    for issue in data["items"]:
        print(f"title: {issue['title']}\ndate: {issue["updated_at"][:10]}\ncomments: {issue["comments"]}\nlink: {issue["html_url"]}\n")
