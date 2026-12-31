
import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read GitHub token
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

# GitHub repository details
OWNER = "K-Sahana-9406"
REPO = "todo-sqa"
RUN_ID = "52742371623"

# GitHub API endpoint
url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/runs/{RUN_ID}"

# Request headers
headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28"
}

# Send GET request
response = requests.get(url, headers=headers, timeout=30)

# Check whether request was successful
response.raise_for_status()

# Convert JSON response into Python dictionary
run_data = response.json()

# Display important workflow details
print("Workflow Name:", run_data["name"])
print("Run ID:", run_data["id"])
print("Status:", run_data["status"])
print("Conclusion:", run_data["conclusion"])
print("Branch:", run_data["head_branch"])
print("Commit:", run_data["head_sha"])
print("Run URL:", run_data["html_url"])
