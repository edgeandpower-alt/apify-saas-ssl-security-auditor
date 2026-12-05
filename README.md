# ⚡ SaaS Security Headers, TTFB Speed & Compliance Auditor

> Score any SaaS or web-app domain (0-100) for HTTP security headers (HSTS, CSP, X-Frame-Options) and server TTFB latency.

---

## 🎯 Use Cases
- **SaaS Founders:** Pass enterprise security questionnaires before launch.
- **DevOps & Agencies:** Audit client domains in bulk for missing headers.
- **Performance Teams:** Benchmark TTFB response latency across endpoints.

---

## 📥 Example Input (`INPUT.json`)
```json
{
  "targetUrls": ["https://edgeandpower-alt.github.io/smart-calc-hub/"]
}
```

---

## 📤 Example Output (`Dataset JSON / CSV / Excel`)
```json
{
  "url": "https://example.com/",
  "http_status": 200,
  "ttfb_ms": 95.4,
  "security_score": 80,
  "headers_present": ["strict-transport-security", "x-frame-options"]
}
```

---

## 🛠️ How to Run
1. Click **Try for free** / **Start**.
2. Enter your target URL or keyword in the visual input form.
3. Export your structured dataset as **JSON, CSV, or Excel**.
