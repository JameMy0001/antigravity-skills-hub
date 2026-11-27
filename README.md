# Antigravity Skills Hub

A curated, anti-bloat **8-Stage SDLC Agent Skills Vault** (58 core Vault skills + Antigravity native plugins) engineered for Google Antigravity, Obsidian, and cross-agent workflows.

## Architecture Overview

- **Zero-Shadowing Clean Split**: Cursor-only skills live in `Skills-Cursor/`, while `Skills/` links directly to `~/.gemini/config/skills` with zero wasted context budget.
- **Native Antigravity Plugins**: `superpowers` (v7.0.2), `supabase` (v0.1.17), `context7` (v1.0.1), `obsidian` (v1.2.3), `modern-web-guidance-plugin` (v1.0.2), `vercel-plugin` (v0.56.0), `chrome-devtools-plugin` (v1.10.1), and `sonarqube` (v2.7.0) run natively as plugins.
- **Curated Skill Evolution Engine (`skill-evolution`)**: Enforces the 4-tier anti-bloat gate, Rule of 10, and centralized telemetry in `00 - 📜 Skills Execution Ledger.md`.
- **Zero Decorative Emoji Protocol**: Strictly enforced across source code, commit messages, headings, and skill documentation.

## Quick Start

```bash
chmod +x setup.sh && ./setup.sh
./.venv/bin/python verify_skills_vault.py
```

## Skill Catalog (58 Active Vault Skills Across 8 Stages)

### Stage 1: New Features & Architecture (11 skills)

| Skill | Description |
|---|---|
| `api-design` | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate ... |
| `architecture-diagram` | Generate dark-themed SVG architecture, cloud infrastructure, and system flow diagrams embedded in standalone interactive HTML. |
| `backend-patterns` | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next... |
| `enterprise-multi-agent-system` | Architecture, governance, and operational standards for enterprise-grade multi-agent systems (21 agents, 7 divisions) running o... |
| `expo-native-ui` | Build beautiful, native-feeling Expo screens. Covers Apple HIG styling, semantic colors, native controls, SF Symbols, media, vi... |
| `expo-router` | Navigation and routing for Expo Router. Covers file-based routes, groups and dynamic routes, folder organization, Link with pre... |
| `expo-upgrade` | Guidelines for upgrading Expo SDK versions and fixing dependency issues |
| `fastapi-backend` | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, a... |
| `modern-python` | Configures Python projects with modern tooling (`uv`, `ruff`, `ty`, PEP 723, PEP 735, `prek`). |
| `python-testing` | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use whe... |
| `tdd-workflow` | Use this skill when writing new features, fixing bugs, or refactoring code. Enforces test-driven development with 80%+ coverage... |

### Stage 2: Bug Fixing & Root Cause (1 skills)

| Skill | Description |
|---|---|
| `orch-fix-defect` | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating ea... |

### Stage 3: Database & Containers (2 skills)

| Skill | Description |
|---|---|
| `database-migrations` | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurren... |
| `docker-and-compose` | Production containerization patterns, multi-stage Dockerfiles, Docker Compose orchestrations, non-root security hardening, and ... |

### Stage 4: Web, Mobile UI & Browser (9 skills)

| Skill | Description |
|---|---|
| `automate-ku` | Production-grade automated system for executing KU Mastery (mastery-ku.com) Moodle LMS coursework, interactive H5P modules, SCO... |
| `claude-design` | World-class frontend UI/UX design craft with dual-mode delivery (standalone HTML artifacts with Tweaks panel and production Rea... |
| `nextjs-fullstack` | Fullstack Next.js 16+ App Router engineering, React 19 Server Components and Actions, proxy.ts routing boundaries, explicit "us... |
| `playwright-cli` | Automate browser interactions, test web pages and work with Playwright tests. |
| `playwright-trace` | Inspect Playwright trace zip files from CLI: list actions, view requests, inspect console errors, snapshots, and execution scre... |
| `speexx-automation` | Automates Speexx language learning courseware (CEFR levels A1, A2, B1, etc.) and timed Level Exit Tests via Chrome DevTools Pro... |
| `ui-ux-pro-max` | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixin... |
| `vercel-composition-patterns` | Scalable React 19 composition patterns: compound components, eliminating boolean prop explosion, explicit variants, and context decoupling. |
| `web-design-guidelines` | Audits UI code against Vercel Web Interface Guidelines for accessibility, focus states, semantics, forms, and layout quality. |

### Stage 5: Security & Code Quality (10 skills)

| Skill | Description |
|---|---|
| `agent-security-hardening` | Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage... |
| `audit-context-building` | Deep invariant and assumption mapping across functions and call chains prior to bug hunting, threat modeling, or security audits. |
| `determine_threat_model` | Build a threat model for the repository or component to identify entry points, trust boundaries, sensitive data paths, attack s... |
| `differential-review` | Performs security-focused differential review of code changes. Adapts analysis depth to codebase size, uses git blame for conte... |
| `error-handling` | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit b... |
| `no-emoji-minimalism` | Strictly enforces plain text typography and eliminates decorative emojis across source code, commit messages, technical documen... |
| `review-security` | Security review workflow for PRs, diffs, APIs, and agent codebases. Coordinates differential security review, fail-open insecur... |
| `sharp-edges` | Identifies error-prone APIs, dangerous configurations, and footgun designs that enable security mistakes. Use when reviewing AP... |
| `supply-chain-risk-auditor` | Audits a project's dependencies for supply-chain risk: version-matched advisories for direct dependencies and the full lockfile... |
| `variant-analysis` | Hunts sibling instances of a confirmed bug or vulnerability across a codebase using progressive ripgrep, Semgrep, and CodeQL patterns. |

### Stage 6: Git, CI/CD & Release (6 skills)

| Skill | Description |
|---|---|
| `autopilot` | Keep a PR merge-ready by triaging comments, resolving clear conflicts, and fixing CI in a loop. |
| `eas-workflows` | Helps understand and write EAS workflow YAML files for Expo projects. Use this skill when the user asks about CI/CD or workflow... |
| `git-workflow` | Git workflow patterns including branching strategies, commit conventions, merge vs rebase, conflict resolution, and collaborati... |
| `github-pr-workflow` | GitHub PR lifecycle: branch, commit with conventional standards, open PR with templates, monitor CI checks, and merge safely. |
| `kubernetes-manifests` | Production-grade Kubernetes manifests, Deployments with zero-downtime rolling updates, Services, Ingress with TLS, ConfigMaps, ... |
| `split-to-prs` | Split current work into small reviewable PRs. Use when the user asks to split a chat, set of changes, branch, or PR. |

### Stage 7: Tooling, MCP & Agent Ops (12 skills)

| Skill | Description |
|---|---|
| `agent-introspection-debugging` | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection report... |
| `baoyu-infographic` | Convert complex technical concepts and workflows into visual infographics with 21 layouts and 21 styles (Morandi, hand-drawn, t... |
| `codebase-onboarding` | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions,... |
| `codex-computer-use` | Control macOS apps, desktop windows, mouse, keyboard, and signed-in browsers through the connected Codex Computer Use MCP serve... |
| `create-skill` | Create new skills, modify and improve existing skills, run evals, benchmark performance, and optimize skill descriptions for ac... |
| `excalidraw` | Create and edit hand-drawn Excalidraw JSON diagrams: architecture layouts, flowcharts, sequence diagrams, and visual system maps. |
| `llm-wiki` | Karpathy's LLM Wiki: build and query an interlinked Markdown knowledge base for deep research, engineering notes, and codebase ... |
| `mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services throug... |
| `reverse-engineer-anything` | Reverse engineer native, managed, Electron/JS, packaged, firmware, and browser targets + build AgentEnv bundles with REA v63 (`rea-agents` v6.10.1). |
| `skill-evolution` | Curated, anti-bloat skill evolution engine. Extracts high-value architectural lessons, consolidates heuristic rules (max 10 rul... |
| `tmux` | Remote-control tmux sessions for interactive CLIs by sending keystrokes and scraping pane output for persistent background proc... |
| `visualloop` | Auto-launches the VisualLoop desktop app whenever generating or modifying visual artifacts (SVG, HTML UI, diagrams, slides, moc... |

### Stage 8: Productivity & Documents (7 skills)

| Skill | Description |
|---|---|
| `document-design` | Production-grade editorial document styling, publication design, 60-30-10 color harmony, Edward Tufte table rules, typographic ... |
| `docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.do... |
| `ocr-and-documents` | Extract text, tables, and mathematical formulas from scanned PDFs, images, and papers using PyMuPDF and Marker-PDF OCR. |
| `pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs... |
| `powerpoint` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide... |
| `xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, r... |
| `youtube-anime-metadata` | Standardizes high-CTR viral YouTube metadata generation for anime/donghua/wuxia novel videos for ROCK Spoiler. Generates 5 vira... |
