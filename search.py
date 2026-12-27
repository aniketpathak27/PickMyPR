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
    for number, issue in enumerate(data["items"], start=1):
        print(f"{number}. title: {issue['title']}\ndate: {issue['updated_at'][:10]}\ncomments: {issue['comments']}\nlink: {issue['html_url']}\n")

while True:
    try:
        choice = int(input("Pick a number: "))
        
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    else:
        if 1 <= choice <= len(data["items"]):
            selected = data["items"][choice - 1]
            print(selected["title"])
            print(selected["html_url"])
            print(selected["body"])
            break

        else:
            print("That number is not in the list.")
            continue