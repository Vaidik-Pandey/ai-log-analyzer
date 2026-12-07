# AI-Powered Log Analyzer

## 📌 Overview

In cloud environments, servers generate massive amounts of log data. Finding the root cause of a crash manually is time-consuming. This project is an automated Python workflow designed for **Cloud Administrators** and **SREs (Site Reliability Engineers)**. It parses server logs, filters out the noise (INFO/DEBUG lines), and uses an LLM to perform automated Root Cause Analysis (RCA) and generate incident response steps.

## 🛠️ Tech Stack

- **Language:** Python
- **AI Integration:** Groq API (OpenAI GPT-OSS-20B model)
- **Environment:** python-dotenv
- **Log Parsing:** Python `re` (Regular Expressions)

## ⚙️ How It Works

1.  **Log Ingestion:** Reads a raw `server.log` file.
2.  **Filtering:** Uses regex to extract only `ERROR` and `FATAL` lines, ignoring standard operational logs.
3.  **AI Analysis:** Sends the filtered error context to the Groq LLM with a prompt acting as an SRE.
4.  **Output:** Generates a Root Cause Analysis and a step-by-step remediation plan.

## 📊 Example Output

```text
🚨 AI INCIDENT RESPONSE REPORT:

**Root Cause Analysis**
The service repeatedly timed out after 30 s trying to obtain a JDBC connection, followed by a fatal “pool exhausted” error. This indicates the database host was unreachable (network partition, DB process crashed, or firewall blocking the port), causing every connection attempt to fail and exhausting the pool’s idle connections.

**Recommended Fix**
1. **Verify DB availability** – SSH into the DB host and run `systemctl status <db-service>` or `pg_isready`/`mysqladmin ping`.
2. **Check network connectivity** – From the application server run `ping <db-host>` and `telnet <db-host> <port>`; inspect firewalls (iptables, cloud security groups) for allowed traffic.
3. **Restart the DB service** if it’s stopped, or remediate the underlying crash (check logs, disk space, memory).
4. **Validate JDBC URL, credentials, and TLS settings** to rule out authentication failures.
5. **Inspect connection-pool metrics** (max size, idle timeout) and adjust `maxPoolSize` or `connectionTimeout` to better match load.
```
