import requests

API = "https://api.github.com"

phrases = [
        "i'll work", "i will work", "assign me", "assign this to me",
        "can i work", "i'll take this", "working on this",
        "i can take this", "like to work on this",
        "like to claim this", "i can fix this",
    ]

def search_issues(language, keyword):
    query = (f'label:"good first issue" state:open type:issue no:assignee language:{language} {keyword} -linked:pr')
    params = {"q": query,"sort" : "updated","per_page": 10}

    response = requests.get(f"{API}/search/issues, params={params}, timeout=10")
    response.raise_for_status()

    return response.json()["items"]


def check_comments(issue):
    response = requests.get(issue["comments_url"],timeout=10)
    response.raise_for_status()
    claims = []

    for comment in response.json():
        comments = (comment["body"] or "").lower().replace("'","’")

        if any(phrase in comments for phrase in phrases):
            claims.append(comment)

    return claims

        
def get_issue(link):
    parts = link.strip().split("/")

    if len(parts) < 7 or parts[2] != "github.com" or parts[5] != "issues":
        raise ValueError("Not a github issue link!")

    url = (f"{API}/repos/{parts[3]}/{parts[4]}/issues/{parts[6]}")
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()