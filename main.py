import requests

link = input("Enter the link of repo to search:")

part_url = (link.split("/"))
print(part_url)
print(f"Source: {part_url[2]}\nOrg: {part_url[3]}\nProject: {part_url[4]}\nIssue: {part_url[6]}")

api_url = (f"https://api.github.com/repos/{part_url[3]}/{part_url[4]}/issues/{part_url[6]}")

response = requests.get(api_url)

data = response.json()
print(data["title"])

if not data["assignees"]:
    print("Free: No one is assigned")
else:
    username = data["assignees"][0]["login"]
    print(f"Taken: {username} is assigned to this issue")