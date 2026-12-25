link = input("Enter the link of repo to search:")

short = (link.split("/"))
print(short)
print(f"Source: {short[2]}\nOrg: {short[3]}\nProject: {short[4]}\nIssue: {short[6]}")