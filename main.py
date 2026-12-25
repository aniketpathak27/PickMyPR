import requests

link = input("Enter the link of repo to search:")

short = (link.split("/"))
print(short)
print(f"Source: {short[2]}\nOrg: {short[3]}\nProject: {short[4]}\nIssue: {short[6]}")

flink = (f"https://api.github.com/repos/{short[3]}/{short[4]}/issues/{short[6]}")

response = requests.get(flink)

data = response.json()
print(data["title"])
print(data["assignee"])

# if data["assignees"] == "None":
#     print("No one is assigned")

# else:
#     print(f"{data["assignee"]} is assigned to this issue")