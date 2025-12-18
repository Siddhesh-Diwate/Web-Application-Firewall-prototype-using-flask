# Web Application Firewall Prototype using Flask

## About
This is a simple **Web Application Firewall (WAF) prototype** built using **Python and Flask**.  
The project is created only to understand **web security concepts** like SQL Injection, XSS, and request filtering.

---

## What this WAF does
- Detects basic **SQL Injection**
- Detects basic **XSS attacks**
- Decodes URL-encoded payloads
- Blocks malicious requests
- Logs blocked attacks
- Implements basic rate limiting (concept)

---

## Example Attacks Blocked

### SQL Injection
?id=1 or 1=1
?id=1%20or%201=1

### XSS
?q=<script>alert(1)</script>
?q=%3Cscript%3Ealert(1)%3C/script%3E

---

## How it works (Simple)
1. User sends a request  
2. WAF receives the request  
3. URL is decoded  
4. Input is checked using security rules  
5. If attack found → request blocked  
6. If normal → request allowed  

---

## Problems Faced & Solutions

**Problem:** Python and pip not detected  
**Solution:** Installed Python and added it to PATH  

**Problem:** Normal requests blocked (false positives)  
**Solution:** Stopped scanning HTTP headers  

**Problem:** Encoded attacks bypassed detection  
**Solution:** Added URL decoding before checking  

**Problem:** Logs were too long and noisy  
**Solution:** Reduced logs to single clean lines  

---

## How to Run
pip install flask
py app.py

Open:
http://127.0.0.1:5000/

---

## Logs
Blocked attacks are stored in `waf.log` with:
Time | IP | Reason | Payload

---

## Note
This is a **learning prototype**, not a production WAF.
