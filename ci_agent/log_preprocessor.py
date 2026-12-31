from pathlib import Path
import re
import json

def read_log_file(file_path):
    log_path = Path(file_path)
    with log_path.open("r", encoding="utf-8", errors="replace") as file:
        lines = file.readlines()
    return lines

def clean_log_line(line):
    # Remove BOM
    line = line.replace("\ufeff", "")
    line = line.replace("ï»¿", "")
    # Remove ANSI escape codes
    ansi_pattern = r"\x1B\[[0-?]*[ -/]*[@-~]"
    line = re.sub(ansi_pattern, "", line)
    return line.strip()

def remove_group_markers(lines):
    cleaned_lines = []
    for line in lines:
        if "##[group]" in line or "##[endgroup]" in line:
            continue
        cleaned_lines.append(line)
    return cleaned_lines

def classify_log_line(line):
    lower_line = line.lower()

    if "##[error]" in lower_line or "traceback (most recent call last)" in lower_line:
        return "ERROR"

    elif "##[warning]" in lower_line or "warning:" in lower_line:
        return "WARNING"

    else:
        return "INFO"

def extract_log_details(line):
    import re

    pattern = r"^(\d{4}-\d{2}-\d{2}T\S+Z)\s+(.*)$"
    match = re.match(pattern, line)

    if match:
        return {
            "timestamp": match.group(1),
            "message": re.sub(
            r"##\[(?:warning|error)\]",
            "",
            match.group(2)
            ).strip()
        }

    return {
        "timestamp": None,
        "message": line
    }

def preprocess_log_file(file_path):
    raw_lines = read_log_file(file_path)
    cleaned_lines = [
        clean_log_line(line)
        for line in raw_lines
    ]
    filtered_lines = remove_group_markers(cleaned_lines)
    structured_logs = []
    for line in filtered_lines:
        details = extract_log_details(line)
        log_entry = {
            "timestamp": details["timestamp"],
            "level": classify_log_line(line),
            "message": details["message"]
        }
        structured_logs.append(log_entry)
    return structured_logs

def save_structured_logs(logs, output_path):
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8") as file:
        json.dump(logs, file, indent=4)
    return output_file