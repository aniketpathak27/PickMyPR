import requests

link = input("Enter the link of repo to search:")

short = (link.split("/"))
print(short)
print(f"Source: {short[2]}\nOrg: {short[3]}\nProject: {short[4]}\nIssue: {short[6]}")

flink = (f"https://api.github.com/repos/{short[3]}/{short[4]}/issues/{short[6]}")

response = requests.get(flink)

data = response.json()
print(data["title"])

if not data["assignees"]:
    print("Free: No one is assigned")
else:
    username = data["assignees"][0]["login"]
    print(f"Taken: {username} is assigned to this issue")