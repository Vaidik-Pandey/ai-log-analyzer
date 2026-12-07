import json
import os
import re
from groq import Groq
from dotenv import load_dotenv

# 1. Load the API key securely
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("ERROR: Could not find GROQ_API_KEY in .env file.")
    exit()

client = Groq(api_key=api_key)

# 2. Read the server log file
log_file_path = 'server.log'
print(f"Reading log file: {log_file_path}...")

try:
    with open(log_file_path, 'r') as file:
        log_content = file.readlines()
except FileNotFoundError:
    print(f"ERROR: Could not find {log_file_path}")
    exit()

# 3. Filter the logs to find ONLY Errors and Fatal issues
# This is crucial! We don't want to send 10,000 lines of "INFO" to the AI.
print("Filtering logs for Errors and Fatal events...")
error_lines = []

for line in log_content:
    # Check if the line contains "ERROR" or "FATAL"
    if re.search(r'\b(ERROR|FATAL)\b', line):
        error_lines.append(line.strip())

if not error_lines:
    print("No errors found in the log file. System is healthy!")
    exit()

# Join the errors into a single string for the AI
error_summary = "\n".join(error_lines)

print("\n--- Errors found ---")
print(error_summary)
print("--------------------\n")

# 4. Send the errors to the AI for analysis
print("Asking AI to analyze the system failure... (this takes a few seconds)")

prompt = f"""
You are an expert Cloud Support Engineer and Site Reliability Engineer (SRE). 
I am providing you with the ERROR and FATAL lines from a server log file. 

Please analyze these logs and provide:
1. **Root Cause Analysis:** What is the primary reason the system crashed?
2. **Recommended Fix:** What exact steps should the Cloud Administrator take to resolve this issue and prevent it from happening again?

Keep the response professional, clear, and under 200 words.

Here are the error logs:
{error_summary}
"""

chat_completion = client.chat.completions.create(
    messages=[
        {
            "role": "user",
            "content": prompt,
        }
    ],
    model="openai/gpt-oss-20b", # Using the same free model that worked for Project 1
)

# 5. Print the AI's diagnostic report
print("\n===========================================")
print("🚨 AI INCIDENT RESPONSE REPORT:")
print("===========================================\n")
print(chat_completion.choices[0].message.content)
print("\n===========================================")  