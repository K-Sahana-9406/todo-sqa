import os
from dotenv import load_dotenv
from google import genai
import json

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)


def summarize_logs(processed_logs):
    processed_logs = json.dumps(processed_logs, indent=2)
    prompt = f"""
    You are a CI/CD log analysis assistant.

    Analyze the following structured GitHub Actions logs.

    Identify:
    1. Overall workflow result.
    2. Important errors.
    3. Warnings.
    4. Possible reasons for failures.
    5. Suggested actions.

    Logs:
    {processed_logs}

    Provide a clear and concise summary.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text