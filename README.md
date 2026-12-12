# Personal Security Dashboard

A real-time machine security monitor — live dark-mode browser UI streaming system metrics, open ports, running processes, and active connections via WebSockets.

https://github.com/user-attachments/assets/3afe787e-623d-43c4-88b5-324edfc17100

---

## Panels

| Panel | What It Monitors |
|---|---|
| System Health | CPU %, memory %, disk — live line chart |
| Open Ports | Listening ports with owning process — flags dangerous ports in red |
| Running Processes | Top 20 by CPU — flags unexpected root-owned processes |
| Active Connections | Established outbound connections — flags known malware ports |
| Failed Auth *(in progress)* | SSH/sudo failures from auth.log with hourly bar chart |

---

## Alert Engine

Thresholds are checked every tick and pushed to the frontend through the same WebSocket stream. Alerts appear as toast notifications and persist in an on-screen history panel.

| Trigger | Severity |
|---|---|
| CPU above threshold | Critical |
| Memory above threshold | Warning |
| New port opened since last check | Warning |
| Unexpected root-owned process | Warning |
| 5+ failed logins in 60 seconds | Critical |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.12, FastAPI |
| System Data | psutil |
| Data Validation | Pydantic v2 |
| Real-time | WebSockets |
| Frontend | Vanilla JS, Chart.js |
| Containerisation | Docker, Docker Compose |

---

## Architecture

```
Browser
    │  WebSocket ws://localhost:8000/ws
    ▼
FastAPI
    ├── HealthCollector     → psutil (CPU, memory, disk)
    ├── PortsCollector      → psutil.net_connections(LISTEN)
    ├── ProcessCollector    → psutil.process_iter()
    ├── ConnectionsCollector → psutil.net_connections(ESTABLISHED)
    ├── AlertService        → threshold checks → AlertEvent
    └── HistoryService      → deque(maxlen=300) per metric
```

Each collector inherits from an abstract `BaseCollector` enforcing a `collect() -> dict` interface.

---

## Getting Started

```bash
git clone https://github.com/jeushdev/system-security-dashboard
cd system-security-dashboard
cp .env.example .env
docker compose up
```

Open `http://localhost:8080` in your browser. See [SECURITY.md](SECURITY.md) for the access controls. Linux recommended — auth log parsing requires `/var/log/auth.log`.

**Configuration** — edit `.env` to adjust thresholds:
```
POLL_INTERVAL=2
CPU_ALERT_THRESHOLD=85.0
MEMORY_ALERT_THRESHOLD=80.0
```

---

## What I Learned

Choosing FastAPI over Flask came down to async being a first-class requirement for WebSockets. Designing a `BaseCollector` abstract class before writing any collector meant I could add a new data source without touching existing code. The alert engine taught me to think in state — detecting that a port is *new* requires remembering what existed before, which is a different problem to detecting a threshold breach.

---


## Related Projects

- [Python Web Application Firewall](https://github.com/jeushdev/modular-python-waf) — production-grade WAF with SQLi/XSS interception, OOP/SOLID, Docker, Pytest
- [Zero-Knowledge Security Station](https://github.com/jeushdev/modular-perimeter-vault ) — AES-256-GCM vault with PBKDF2 and Layer 2 ARP watchdog

---

**Jeush Samuel Bantayaon** · Year 2 CS @ BatStateU · Cybersecurity
[GitHub](https://github.com/jeushdev) · [LinkedIn](https://www.linkedin.com/in/jeush-samuel-bantayaon-2ab40b370/)
