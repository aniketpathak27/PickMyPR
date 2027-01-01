import requests

from core import search_issues, check_comments

language = input("Enter language: ")
keyword = input("Keyword: ")

try:
    issues = search_issues(language, keyword)

    if not issues:
        print("No issues found")
    else:
        for number, issue in enumerate(issues, start=1):
            print(f"{number}. {issue['title']}\n{issue['html_url']}\n")

        while True:
            try:
                choice = int(input("Pick a number: "))
            except ValueError:
                print("Enter a number.")
                continue
            if 1 <= choice <= len(issues):
                break
            print("Not in the list.")

        claims = check_comments(issues[choice - 1])
        
        if claims:
            print("Someone may be working on it:")
            for c in claims:
                print(c["user"]["login"], c["created_at"][:10])
        else:
            print("Looks free to take")

except requests.exceptions.RequestException as error:
    print("GitHub request failed:", error)