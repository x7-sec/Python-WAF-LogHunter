# 🛡️ Python Web Application Firewall (WAF) & OWASP Log Hunter

A lightweight, signature-based Web Application Firewall (WAF) and HTTP request analyzer built with Python. It inspects incoming web traffic and server logs for **OWASP Top 10** attack vectors, maps detected payloads to **MITRE ATT&CK** techniques, and enforces automated blocking actions (`HTTP 403 Forbidden`).

## 🚀 Key Features
* **OWASP Top 10 Signature Detection:** Identifies SQL Injection, Cross-Site Scripting (XSS), Directory Traversal, and OS Command Injection payloads using compiled regex rules.
* **MITRE ATT&CK Classification:** Automatically tags malicious requests with corresponding framework IDs (`T1190`, `T1059.007`, `T1083`, `T1059`).
* **Zero External Dependencies:** Built purely with Python's standard library (`re`), making it fast, portable, and easy to integrate into existing web proxies or log pipelines.

## 🛠️ Tech Stack
* **Language:** Python 3
* **Core Module:** `re` (Regular Expressions)

## ⚙️ How to Run
Run the interactive WAF analyzer:
```bash
python3 waf_analyzer.py
```
