
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

OWNER = "K-Sahana-9406"
REPO = "todo-sqa"
RUN_ID = "52742371623"

headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "X-GitHub-Api-Version": "2022-11-28"
}

# Step 1: Get all jobs belonging to this workflow run
jobs_url = (
    f"https://api.github.com/repos/{OWNER}/{REPO}"
    f"/actions/runs/{RUN_ID}/jobs"
)

response = requests.get(jobs_url, headers=headers, timeout=30)
response.raise_for_status()

jobs = response.json()["jobs"]

# Step 2: Create folder for storing logs
log_folder = Path("ci_logs")
log_folder.mkdir(exist_ok=True)

# Step 3: Download logs for every job
for job in jobs:

    job_id = job["id"]
    job_name = job["name"]

    print(f"Downloading logs for: {job_name}")

    logs_url = (
        f"https://api.github.com/repos/{OWNER}/{REPO}"
        f"/actions/jobs/{job_id}/logs"
    )

    log_response = requests.get(
        logs_url,
        headers=headers,
        timeout=60
    )

    log_response.raise_for_status()

    # Save logs as plain-text file
    log_file = log_folder / f"job_{job_id}.txt"

    log_file.write_text(
        log_response.text,
        encoding="utf-8"
    )

    print(f"Saved: {log_file}")

print("\nAll job logs downloaded!")
