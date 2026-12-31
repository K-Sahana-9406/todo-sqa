import json
from pathlib import Path


def save_report(run_id, run_data, jobs, summaries):

    report = {
        "workflow_run_id": run_id,
        "workflow_name": run_data["name"],
        "workflow_status": run_data["status"],
        "workflow_conclusion": run_data["conclusion"],
        "total_jobs": len(jobs),
        "job_summaries": summaries,
    }

    report_folder = Path("reports") / str(run_id)
    report_folder.mkdir(parents=True, exist_ok=True)

    report_file = report_folder / "summary.json"

    with report_file.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return report_file
