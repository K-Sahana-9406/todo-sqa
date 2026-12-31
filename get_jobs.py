
import os
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

OWNER = "K-Sahana-9406"
REPO = "todo-sqa"
RUN_ID = "52742371623"

# GitHub API endpoint to list jobs
url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/runs/{RUN_ID}/jobs"

headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28"
}

# Send request to GitHub
response = requests.get(url, headers=headers, timeout=30)
response.raise_for_status()

# Convert response into Python dictionary
data = response.json()

# Extract the jobs list
jobs = data["jobs"]

print("Total jobs:", len(jobs))

for job in jobs:
    print("-----------------------------")
    print("Job ID:", job["id"])
    print("Job Name:", job["name"])
    print("Status:", job["status"])
    print("Conclusion:", job["conclusion"])
    print("Started:", job["started_at"])
    print("Completed:", job["completed_at"])
