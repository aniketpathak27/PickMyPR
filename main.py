import requests
from core import get_issue, check_comments

link = input("Enter issue link: ")

try:
    issue = get_issue(link)
    print(issue["title"])

    if issue["state"] == "closed":
        print("Closed: this issue is no longer available")
    elif issue["assignees"]:
        print(f"Taken: {issue['assignees'][0]['login']} is assigned")
    else:
        claims = check_comments(issue)
        if claims:
            print("Someone may be working on it:")
            for c in claims:
                print(c["user"]["login"], c["created_at"][:10])
        else:
            print("Looks free")

except ValueError as error:
    print(error)

except requests.exceptions.HTTPError as error:
    if error.response.status_code == 404:
        print("Issue not found. Check the link.")
    else:
        print("error from Github Side:", error.response.status_code)

except requests.exceptions.RequestException as error:
    print("Network problem:", error)