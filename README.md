<div align="center">

![Offivo banner](docs/assets/banner.svg)

# Offivo

*A self-hosted 3D dashboard for observing Hermes agents.*

[![CI](https://github.com/OneByJorah/offivo/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/OneByJorah/offivo/actions/workflows/ci.yml)
[![GitHub release](https://img.shields.io/github/v/release/OneByJorah/offivo?label=release)](https://github.com/OneByJorah/offivo/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-FFB300.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/OneByJorah/offivo)](https://github.com/OneByJorah/offivo/stargazers)

</div>

![Offivo dashboard](docs/screenshots/office.png)
![Offivo mobile dashboard](docs/screenshots/office-mobile.png)
![Offivo mobile landing page](docs/screenshots/landing-mobile.png)

Offivo displays agent activity in a 3D office. It can show demo agents, read a local JSON file, poll a Hermes status endpoint, or accept agent updates through a webhook.

## Why This Exists

Agent activity is easier to scan when it is visible in one place. Offivo provides a browser-based office view backed by a small Python server, without requiring Python packages at runtime. It can run with demo data or connect to an existing Hermes setup.

## Features

- **3D office view** — see agents, their status, and current tasks in a spatial layout.
- **Demo data** — open the dashboard without connecting an external service.
- **Hermes API polling** — periodically read agent status from a configured endpoint.
- **JSON file input** — load agent state from a local `agents.json` file.
- **Webhook updates** — send agent state to `POST /webhook/agents`.
- **Live browser updates** — stream refreshed state to connected browsers with Server-Sent Events.
- **Self-hosted deployment** — run the Python standard-library server with Docker Compose.

## Quick Start

```sh
git clone https://github.com/OneByJorah/offivo.git
cd offivo
cp .env.example .env
docker compose up -d --build
```

On Windows PowerShell, replace the copy command with:

```powershell
Copy-Item .env.example .env
```

Open [http://127.0.0.1:9502](http://127.0.0.1:9502). The default Compose port is published on loopback only.

To run without Docker, use Python 3.11 or later:

```sh
python server.py
```

Then open [http://127.0.0.1:9502](http://127.0.0.1:9502).

## Configuration

| Variable | Default | Description |
| --- | --- | --- |
| `PORT` | `9502` | HTTP port used by the server and Compose port mapping. |
| `HOST` | `0.0.0.0` in Compose; `127.0.0.1` when run directly | Address the server listens on. Compose publishes the host port on `127.0.0.1` only. |
| `HERMES_AGENT_API` | unset | Optional URL polled for agent status. |
| `AGENTS_JSON_PATH` | `/app/agents.json` in Compose | Path to an optional local agent-state JSON file. |
| `POLL_INTERVAL_SECONDS` | `5` | Poll interval for the configured Hermes endpoint. |
| `ENABLE_SSE` | `true` | Enable Server-Sent Events for live browser updates. |

Copy `.env.example` to `.env` before starting Compose. Keep credentials and private agent data out of committed configuration.

## Architecture

```mermaid
flowchart LR
    Browser[Browser dashboard] -->|HTTP and SSE| Server[Python HTTP server]
    Hermes[Hermes status API] -->|poll| Server
    File[agents.json] -->|read| Server
    Webhook[Webhook client] -->|POST /webhook/agents| Server
    Server -->|static pages, agent state, config| Browser
```

The server serves the static pages and exposes `GET /api/agents`, `GET /api/config`, and `GET /events`. A successful `GET /api/config` can also be used as a basic health check.

## Roadmap

See the [open issues](https://github.com/OneByJorah/offivo/issues) for planned work and current requests.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Changes to behavior should include a test and update the documentation where needed.

## Security

See [SECURITY.md](SECURITY.md) for reporting instructions. By default, the Compose port is exposed only on the local machine; configure an authenticated TLS reverse proxy before intentionally exposing the service to a network.

## License

Offivo is licensed under the MIT License. See [LICENSE](LICENSE).
