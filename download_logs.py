import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

OWNER = "K-Sahana-9406"
REPO = "todo-sqa"
JOB_ID = "163238541733"

url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/jobs/{JOB_ID}/logs"

headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28",
}

response = requests.get(url, headers=headers, timeout=60)
response.raise_for_status()

log_folder = Path("ci_logs")
log_folder.mkdir(exist_ok=True)

log_file = log_folder / f"job_{JOB_ID}.txt"

log_file.write_text(response.text, encoding="utf-8")

print("Job logs downloaded successfully!")
print("Saved at:", log_file)
print("HTTP status:", response.status_code)
print("Log size:", len(response.text), "characters")
