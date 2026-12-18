# AGENTS.md

Instructions for AI coding agents (OpenCode, Freebuff/Codebuff, Hermes workers, and others). Humans: see [CONTRIBUTING.md](CONTRIBUTING.md).

## Project

- **What it is:** Offivo is a self-hosted 3D dashboard for viewing Hermes agent activity.
- **Stack:** Python standard-library HTTP server, static HTML/CSS/JavaScript, and Docker Compose.
- **Run locally:** copy `.env.example` to `.env`, run `docker compose up -d --build`, then open `http://127.0.0.1:9502`.
- **Health check:** `GET /api/config` returns HTTP 200 with server configuration.

## Commands

| Task | Command |
| --- | --- |
| Run tests | `pytest` |
| Lint Python | `ruff check server.py` |
| Build image | `docker build -t offivo .` |
| Validate Compose | `docker compose config -q` |
| Start / stop | `docker compose up -d --build` / `docker compose down` |
| Lint markdown | `npx --yes markdownlint-cli2 "**/*.md" "#node_modules"` |
| Lint Dockerfile | `hadolint Dockerfile` |
| Scan for secrets | `gitleaks detect --redact --no-banner` |
| Screenshots | start the stack, then `node scripts/screenshots.mjs` |

## Rules

1. Work on a branch named `agent/<task>`. Never push to `main`. Open a pull request.
2. Commit messages use Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).
3. Never read, print, or commit secrets. Do not open `.env` files. Use `.env.example` for documentation.
4. Publish host ports on `127.0.0.1`. The container listens on `0.0.0.0` internally so the published port can reach it.
5. Screenshots use demo data only. No real hostnames, IPs, usernames, emails, school or client names.
6. Do not invent facts. If a command, flag, or API is unverified, check the official docs or ask.
7. Verify before reporting done: run the build, run the tests, open the page. Paste real output.
8. Ask before: creating releases or tags, changing repo visibility, deleting files outside your task, or adding dependencies with a network-heavy footprint.

## Style

- Match the existing code style. `.editorconfig` is authoritative.
- README voice: calm, direct, specific. No hype, no filler.
- Design language for any UI: background `#0a0a09`, accent `#FFB300`, font JetBrains Mono.

## Skills

Reusable procedures live in `.agents/skills/`: `repo-polish`, `readme-writer`, `dockerize`, `screenshot-capture`, `security-scrub`, `pr-workflow`, `release-checklist`. Load the one that matches your task.
