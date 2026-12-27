import requests

language = input("Enter language: ")
keyword = input("Keyword to support:")

query = (f'label:"good first issue" state:open type:issue no:assignee language:{language} {keyword} -linked:pr')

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

phrases = [
    "i'll work", "i will work", "assign me", "assign this to me",
    "can i work", "i'll take this", "working on this",
    "i can take this", "like to work on this",
    "like to claim this", "i can fix this",
]
 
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

            response = requests.get(selected["comments_url"], timeout=10)
            comments = response.json()
            if response.status_code != 200:
                print("Could not fetch comments:", response.status_code)
            elif not comments:
                print("No comments yet")
            else:
                claims = []
                for comment in comments:
                    body = (comment["body"] or "").lower().replace("’", "'")
                    if any(phrase in body for phrase in phrases):
                        claims.append(comment)

                if claims:
                    print("Someone may be working on it:")
                    for c in claims:
                        print(c["user"]["login"], c["created_at"][:10])
                else:
                    print("Looks free")
            break

        else:
            print("That number is not in the list.")
            continue

        