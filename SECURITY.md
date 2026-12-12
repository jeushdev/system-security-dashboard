# Security

The dashboard streams process, port and connection data about the host, so it is meant for one machine only.

- Ports are published on 127.0.0.1. Do not expose them to a network without TLS and real authentication in front.
- The WebSocket accepts only the origins in `ALLOWED_ORIGINS` (local defaults).
- Set `DASHBOARD_TOKEN` to require a token, then open the page as `http://localhost:8080/#<token>`. Recommended on shared machines.
- Running the backend outside Docker: use `uvicorn main:app --host 127.0.0.1`.

Found a problem? Open a GitHub security advisory on this repository.
