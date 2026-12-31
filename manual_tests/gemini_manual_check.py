from ci_agent.agent import summarize_logs

sample_logs = [
    {
        "timestamp": "2026-12-31T03:08:19Z",
        "level": "INFO",
        "message": "All 24 tests passed",
    },
    {
        "timestamp": "2026-12-31T03:08:25Z",
        "level": "WARNING",
        "message": "Ruff configuration settings are deprecated",
    },
]

summary = summarize_logs(sample_logs)

print("\nGEMINI SUMMARY:\n")
print(summary)
