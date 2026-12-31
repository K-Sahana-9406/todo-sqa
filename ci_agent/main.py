from fastapi import FastAPI, Request
import json
from ci_agent.github_api import (
    get_workflow_run,
    get_workflow_jobs,
    download_job_logs
)

from ci_agent.log_preprocessor import (
    preprocess_log_file,
    save_structured_logs
)

from ci_agent.agent import summarize_logs
from ci_agent.report_generator import save_report

app = FastAPI()


@app.get("/")
def home():
    return {"message": "CI Log Analysis Agent is running!"}




@app.post("/webhook")
async def github_webhook(request: Request):

    print("GitHub webhook received!")

    # Read incoming request body
    raw_body = await request.body()

    # Decode JSON payload
    payload = json.loads(raw_body)

    action = payload.get("action")

    if action != "completed":
        return {
            "message": "Ignoring workflow event",
            "action": action
        }

    # Extract workflow Run ID
    run_id = payload["workflow_run"]["id"]
    print("Workflow Run ID:", run_id)

    # Fetch workflow details
    run_data = get_workflow_run(run_id)

    print("Workflow Name:", run_data["name"])
    print("Workflow Status:", run_data["status"])
    print("Workflow Conclusion:", run_data["conclusion"])

    # Fetch workflow jobs
    jobs = get_workflow_jobs(run_id)

    print("Total Jobs:", len(jobs))
    summaries = []
    # Download logs for each job
# Download and preprocess logs for each job
    for job in jobs:
        job_id = job["id"]

        # Download raw log
        log_file = download_job_logs(job_id)
        print("Raw log saved:", log_file)

        # Preprocess raw log
        processed_logs = preprocess_log_file(log_file)

        # Generate AI summary using Gemini
        summary = summarize_logs(processed_logs)
        print("\nGemini Summary:")
        print(summary)
        summaries.append({
            "job_id": job_id,
            "job_name": job["name"],
            "job_conclusion": job["conclusion"],
            "summary": summary
        })
        # Save structured JSON
        output_path = f"ci_logs/processed/job_{job_id}.json"
        processed_file = save_structured_logs(
            processed_logs,
            output_path
        )

        print("Processed log saved:", processed_file)
    # Save final workflow report
    report_file = save_report(
        run_id,
        run_data,
        jobs,
        summaries
    )

    print("Final report saved:", report_file)
    return {
        "message": "Webhook received successfully",
        "run_id": run_id,
        "workflow_name": run_data["name"],
        "status": run_data["status"],
        "conclusion": run_data["conclusion"]
    }
