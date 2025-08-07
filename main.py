import requests
from collections import Counter

username = input("Enter GitHub username: ")
url = f"https://api.github.com/users/{username}/repos"

response = requests.get(url)
if response.status_code != 200:
    print("User not found.")
    exit()

repos = response.json()

language_counter = Counter()
top_repo = None

for repo in repos:
    language = repo['language']
    language_counter[language] += 1

    if (top_repo is None or repo['stargazers_count'] > top_repo['stargazers_count']):
        top_repo = repo

print(f"\nUser has {len(repos)} public repositories.")
print(f"Top starred repo: {top_repo['name']} ({top_repo['stargazers_count'] } stars)")

print("\nLanguages used:")
for lang, count in language_counter.items():
    print(f"- {lang}: {count}")

print("\nRepository names:")
for repo in repos:
    print(f"- {repo['name']}")
