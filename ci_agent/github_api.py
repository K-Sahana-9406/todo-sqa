import os
import requests
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OWNER = "K-Sahana-9406"
REPO = "todo-sqa"


def get_workflow_run(run_id):

    url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/runs/{run_id}"

    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    response = requests.get(url, headers=headers, timeout=30)

    response.raise_for_status()

    return response.json()


def get_workflow_jobs(run_id):

    url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/runs/{run_id}/jobs"

    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    response = requests.get(url, headers=headers, timeout=30)

    response.raise_for_status()

    return response.json()["jobs"]


def download_job_logs(job_id):

    url = f"https://api.github.com/repos/{OWNER}/{REPO}/actions/jobs/{job_id}/logs"

    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    response = requests.get(url, headers=headers, timeout=60)

    response.raise_for_status()

    log_folder = Path("ci_logs")
    log_folder.mkdir(exist_ok=True)

    log_file = log_folder / f"job_{job_id}.txt"

    log_file.write_text(response.text, encoding="utf-8")

    return log_file
