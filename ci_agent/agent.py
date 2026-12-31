
import json
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def summarize_logs(processed_logs):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

    client = genai.Client(api_key=api_key)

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
