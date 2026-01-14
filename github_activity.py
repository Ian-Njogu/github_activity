import sys
import requests
def format_event(event):
    event_type = event["type"]
    repo = event["repo"]["name"]
    
    if event_type == "PushEvent":
        commits = len(event["payload"].get("commits", []))
        return f"- Pushed {commits} commit(s) to {repo}"

    
    elif event_type == "IssuesEvent":
        action = event["payload"]["action"]
        return f"- {action.capitalize()} an issue in {repo}"
    
    elif event_type == "WatchEvent":
        return f"- Starred {repo}"
    else:
        return f"- {event_type} in {repo}"
    
if len(sys.argv) != 2:
    print("Usage: github-activity <username>")
    sys.exit(1)

username = sys.argv[1]
url = f"https://api.github.com/users/{username}/events/public"
response = requests.get(url)

if response.status_code == 404:
    print("User not found")
    sys.exit(1)
elif response.status_code != 200:
    print("Error fetching data from GitHub API")
    sys.exit(1)
    
events = response.json()
print(type(events))

if not events:
    print("No recent activity found")
    sys.exit(0)


for event in events[:10]:
    print(format_event(event))