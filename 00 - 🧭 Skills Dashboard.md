---
aliases:
  - Skills Dashboard
  - Skills MOC
  - Skills Directory
tags:
  - moc
  - agent-skills
---

# Agent Skills System: คู่มือและสารบัญ 8 ขั้นตอน (58 Vault Skills + Active Plugins)

ศูนย์กลางจัดเก็บและเรียกใช้งาน **Agent Skills** ตามวงจรพัฒนา **SDLC 8 ขั้นตอน** ซิงค์ตรงสู่ Antigravity (`~/.gemini/config/skills/`) และแยกสกิลเฉพาะทางของ Cursor ไว้ที่ `Skills-Cursor/` เพื่อไม่ให้กินงบ Context ของ Antigravity

> [!NOTE] ระบบการเรียกใช้งาน (Autonomous Dispatch + Single-Agent Guardrail)
> ทำงานแบบ Autonomous Dispatch ดึง Skill อัตโนมัติตามเนื้องานหรือเมื่อสั่ง `/boost` โดยทำงานใน Single-Agent mode เป็นหลัก (เว้นแต่ผู้ใช้สั่งให้สร้าง subagent หรือ `/swarm`)

---

## ทางลัดคู่มือกระบวนการทำงาน (Sequential Workflows)

- [[Workflows/01 - New Feature Workflow|Workflow 1: การพัฒนาฟีเจอร์ใหม่ (Step-by-Step)]]
- [[Workflows/02 - Bug Fixing Workflow|Workflow 2: การแก้บักอย่างเป็นระบบ (Root Cause First)]]
- [[Workflows/03 - Production Release Workflow|Workflow 3: การปล่อยระบบขึ้น Production (Safe Release)]]
- [[Workflows/04 - Autonomous Agent Workflow|Workflow 4: การรันอัตโนมัติและสร้างทักษะ]]
- [[01 - 🗺️ Skills Workflow.canvas|Interactive Workflow Canvas]]
- [[00 - 📜 Skills Execution Ledger|Skills Execution Ledger]]

---

## ปลั๊กอินหลักที่เปิดใช้งานร่วมกับ Vault (Native Antigravity Plugins)

| Plugin | เวอร์ชัน | สกิล/บทบาทหลัก (ไม่ซ้ำกับ Vault) |
| :--- | :---: | :--- |
| `superpowers` | `7.0.2` | `brainstorming`, `writing-plans`, `subagent-driven-development`, `systematic-debugging`, `verification-before-completion`, `using-git-worktrees`, `finishing-a-development-branch`, `receiving-code-review`, `requesting-code-review`, `executing-plans`, `dispatching-parallel-agents`, `test-driven-development`, `writing-skills`, `using-superpowers`, `diagnosing-superpowers` |
| `supabase` | `0.1.17` | `supabase`, `supabase-postgres-best-practices` + Supabase MCP |
| `context7` | `1.0.1` | `context7-mcp` (ดึงเอกสารและโค้ดล่าสุดของทุก Library แบบ Real-time) |
| `obsidian` | `1.2.3` | `obsidian-markdown`, `json-canvas`, `obsidian-bases`, `obsidian-cli`, `obsidian-headless`, `defuddle`, `knap` |
| `modern-web-guidance-plugin` | `1.0.2` | `modern-web-guidance`, `chrome-extensions` |
| `vercel-plugin` | `0.56.0` | `ai-sdk`, `react-best-practices`, `deployments-cicd`, `vercel-cli`, `workflow` + Vercel MCP |
| `chrome-devtools-plugin` | `1.10.1` | `chrome-devtools`, `a11y-debugging`, `debug-optimize-lcp`, `memory-leak-debugging` + Chrome DevTools MCP |
| `sonarqube` | `2.7.0` | `sonar-analyze`, `sonar-fix-issue`, `sonar-quality-gate`, `sonar-triage-dependency-risks` + SonarQube CLI |
| `firebase` | `1.0.3` | `firebase_firestore`, `firebase_auth_basics`, `firebase_security_rules_auditor`, `firebase_data_connect_basics` |
| `gemini-api` | `2.9.0` | `gemini-api-cli`, `gemini-api-dev`, `gemini-live-api-dev`, `gemini-omni-flash-api` |
| `google-cloud-developer` | `1.1.20` | `gcloud`, `google-cloud-recipe-auth`, `finding-google-skills` |
| `figma` / `canva` / `invideo` | `2.2.208` / `1.0.0` / `0.1.5` | Design-to-code, Figma Code Connect, Canva brand checks, and automated video timelines |

---

## สารบัญ Vault Skills แยกตาม 8 ขั้นตอน (58 Skills)

### Stage 1: New Features & Architecture (11 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/api-design/SKILL|`api-design`]] | REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate ... |
| [[Skills/architecture-diagram/SKILL|`architecture-diagram`]] | Generate dark-themed SVG architecture, cloud infrastructure, and system flow diagrams embedded in standalone interactive HTML. |
| [[Skills/backend-patterns/SKILL|`backend-patterns`]] | Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next... |
| [[Skills/enterprise-multi-agent-system/SKILL|`enterprise-multi-agent-system`]] | Architecture, governance, and operational standards for enterprise-grade multi-agent systems (21 agents, 7 divisions) running o... |
| [[Skills/expo-native-ui/SKILL|`expo-native-ui`]] | Build beautiful, native-feeling Expo screens. Covers Apple HIG styling, semantic colors, native controls, SF Symbols, media, vi... |
| [[Skills/expo-router/SKILL|`expo-router`]] | Navigation and routing for Expo Router. Covers file-based routes, groups and dynamic routes, folder organization, Link with pre... |
| [[Skills/expo-upgrade/SKILL|`expo-upgrade`]] | Guidelines for upgrading Expo SDK versions and fixing dependency issues |
| [[Skills/fastapi-backend/SKILL|`fastapi-backend`]] | FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, a... |
| [[Skills/modern-python/SKILL|`modern-python`]] | Configures Python projects with modern tooling (`uv`, `ruff`, `ty`, PEP 723, PEP 735, `prek`). |
| [[Skills/python-testing/SKILL|`python-testing`]] | Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use whe... |
| [[Skills/tdd-workflow/SKILL|`tdd-workflow`]] | Use this skill when writing new features, fixing bugs, or refactoring code. Enforces test-driven development with 80%+ coverage... |

### Stage 2: Bug Fixing & Root Cause (1 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/orch-fix-defect/SKILL|`orch-fix-defect`]] | Orchestrate fixing a bug — reproduce it as a failing regression test, fix to green, review, and gated commit — by delegating ea... |

### Stage 3: Database & Containers (2 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/database-migrations/SKILL|`database-migrations`]] | Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurren... |
| [[Skills/docker-and-compose/SKILL|`docker-and-compose`]] | Production containerization patterns, multi-stage Dockerfiles, Docker Compose orchestrations, non-root security hardening, and ... |

### Stage 4: Web, Mobile UI & Browser (9 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/automate-ku/SKILL|`automate-ku`]] | Production-grade automated system for executing KU Mastery (mastery-ku.com) Moodle LMS coursework, interactive H5P modules, SCO... |
| [[Skills/claude-design/SKILL|`claude-design`]] | World-class frontend UI/UX design craft with dual-mode delivery (standalone HTML artifacts with Tweaks panel and production Rea... |
| [[Skills/nextjs-fullstack/SKILL|`nextjs-fullstack`]] | Fullstack Next.js 16+ App Router engineering, React 19 Server Components and Actions, proxy.ts routing boundaries, explicit "us... |
| [[Skills/playwright-cli/SKILL|`playwright-cli`]] | Automate browser interactions, test web pages and work with Playwright tests. |
| [[Skills/playwright-trace/SKILL|`playwright-trace`]] | Inspect Playwright trace zip files from CLI: list actions, view requests, inspect console errors, snapshots, and execution scre... |
| [[Skills/speexx-automation/SKILL|`speexx-automation`]] | Automates Speexx language learning courseware (CEFR levels A1, A2, B1, etc.) and timed Level Exit Tests via Chrome DevTools Pro... |
| [[Skills/ui-ux-pro-max/SKILL|`ui-ux-pro-max`]] | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixin... |
| [[Skills/vercel-composition-patterns/SKILL|`vercel-composition-patterns`]] | Scalable React 19 composition patterns: compound components, eliminating boolean prop explosion, explicit variants, and context decoupling. |
| [[Skills/web-design-guidelines/SKILL|`web-design-guidelines`]] | Audits UI code against Vercel Web Interface Guidelines for accessibility, focus states, semantics, forms, and layout quality. |

### Stage 5: Security & Code Quality (10 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/agent-security-hardening/SKILL|`agent-security-hardening`]] | Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage... |
| [[Skills/audit-context-building/SKILL|`audit-context-building`]] | Deep invariant and assumption mapping across functions and call chains prior to bug hunting, threat modeling, or security audits. |
| [[Skills/determine_threat_model/SKILL|`determine_threat_model`]] | Build a threat model for the repository or component to identify entry points, trust boundaries, sensitive data paths, attack s... |
| [[Skills/differential-review/SKILL|`differential-review`]] | Performs security-focused differential review of code changes. Adapts analysis depth to codebase size, uses git blame for conte... |
| [[Skills/error-handling/SKILL|`error-handling`]] | Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit b... |
| [[Skills/no-emoji-minimalism/SKILL|`no-emoji-minimalism`]] | Strictly enforces plain text typography and eliminates decorative emojis across source code, commit messages, technical documen... |
| [[Skills/review-security/SKILL|`review-security`]] | Security review workflow for PRs, diffs, APIs, and agent codebases. Coordinates differential security review, fail-open insecur... |
| [[Skills/sharp-edges/SKILL|`sharp-edges`]] | Identifies error-prone APIs, dangerous configurations, and footgun designs that enable security mistakes. Use when reviewing AP... |
| [[Skills/supply-chain-risk-auditor/SKILL|`supply-chain-risk-auditor`]] | Audits a project's dependencies for supply-chain risk: version-matched advisories for direct dependencies and the full lockfile... |
| [[Skills/variant-analysis/SKILL|`variant-analysis`]] | Hunts sibling instances of a confirmed bug or vulnerability across a codebase using progressive ripgrep, Semgrep, and CodeQL patterns. |

### Stage 6: Git, CI/CD & Release (6 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/autopilot/SKILL|`autopilot`]] | Keep a PR merge-ready by triaging comments, resolving clear conflicts, and fixing CI in a loop. |
| [[Skills/eas-workflows/SKILL|`eas-workflows`]] | Helps understand and write EAS workflow YAML files for Expo projects. Use this skill when the user asks about CI/CD or workflow... |
| [[Skills/git-workflow/SKILL|`git-workflow`]] | Git workflow patterns including branching strategies, commit conventions, merge vs rebase, conflict resolution, and collaborati... |
| [[Skills/github-pr-workflow/SKILL|`github-pr-workflow`]] | GitHub PR lifecycle: branch, commit with conventional standards, open PR with templates, monitor CI checks, and merge safely. |
| [[Skills/kubernetes-manifests/SKILL|`kubernetes-manifests`]] | Production-grade Kubernetes manifests, Deployments with zero-downtime rolling updates, Services, Ingress with TLS, ConfigMaps, ... |
| [[Skills/split-to-prs/SKILL|`split-to-prs`]] | Split current work into small reviewable PRs. Use when the user asks to split a chat, set of changes, branch, or PR. |

### Stage 7: Tooling, MCP & Agent Ops (12 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/agent-introspection-debugging/SKILL|`agent-introspection-debugging`]] | Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection report... |
| [[Skills/baoyu-infographic/SKILL|`baoyu-infographic`]] | Convert complex technical concepts and workflows into visual infographics with 21 layouts and 21 styles (Morandi, hand-drawn, t... |
| [[Skills/codebase-onboarding/SKILL|`codebase-onboarding`]] | Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions,... |
| [[Skills/codex-computer-use/SKILL|`codex-computer-use`]] | Control macOS apps, desktop windows, mouse, keyboard, and signed-in browsers through the connected Codex Computer Use MCP serve... |
| [[Skills/create-skill/SKILL|`create-skill`]] | Create new skills, modify and improve existing skills, run evals, benchmark performance, and optimize skill descriptions for ac... |
| [[Skills/excalidraw/SKILL|`excalidraw`]] | Create and edit hand-drawn Excalidraw JSON diagrams: architecture layouts, flowcharts, sequence diagrams, and visual system maps. |
| [[Skills/llm-wiki/SKILL|`llm-wiki`]] | Karpathy's LLM Wiki: build and query an interlinked Markdown knowledge base for deep research, engineering notes, and codebase ... |
| [[Skills/mcp-builder/SKILL|`mcp-builder`]] | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services throug... |
| [[Skills/reverse-engineer-anything/SKILL|`reverse-engineer-anything`]] | Reverse engineer native, managed, Electron/JS, packaged, firmware, and browser targets + build AgentEnv bundles with REA v63 (`rea-agents` v6.10.1). |
| [[Skills/skill-evolution/SKILL|`skill-evolution`]] | Curated, anti-bloat skill evolution engine. Extracts high-value architectural lessons, consolidates heuristic rules (max 10 rul... |
| [[Skills/tmux/SKILL|`tmux`]] | Remote-control tmux sessions for interactive CLIs by sending keystrokes and scraping pane output for persistent background proc... |
| [[Skills/visualloop/SKILL|`visualloop`]] | Auto-launches the VisualLoop desktop app whenever generating or modifying visual artifacts (SVG, HTML UI, diagrams, slides, moc... |

### Stage 8: Productivity & Documents (7 skills)

| ทักษะ (Skill) | หน้าที่และจังหวะเวลาที่เรียกใช้ |
| :--- | :--- |
| [[Skills/document-design/SKILL|`document-design`]] | Production-grade editorial document styling, publication design, 60-30-10 color harmony, Edward Tufte table rules, typographic ... |
| [[Skills/docx/SKILL|`docx`]] | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templates (.do... |
| [[Skills/ocr-and-documents/SKILL|`ocr-and-documents`]] | Extract text, tables, and mathematical formulas from scanned PDFs, images, and papers using PyMuPDF and Marker-PDF OCR. |
| [[Skills/pdf/SKILL|`pdf`]] | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs... |
| [[Skills/powerpoint/SKILL|`powerpoint`]] | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide... |
| [[Skills/xlsx/SKILL|`xlsx`]] | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, r... |
| [[Skills/youtube-anime-metadata/SKILL|`youtube-anime-metadata`]] | Standardizes high-CTR viral YouTube metadata generation for anime/donghua/wuxia novel videos for ROCK Spoiler. Generates 5 vira... |

---

## โครงสร้างการเชื่อมต่อ AI
- **Antigravity Global Skills**: `~/.gemini/config/skills/` -> ชี้ตรงมายัง `Skills/` (เฉพาะสกิลที่ใช้งานได้จริงบน Antigravity)
- **Cursor IDE Skills**: `~/.cursor/skills/` -> รวมลิงก์ทั้ง `Skills/` และ `Skills-Cursor/`
- **Python Environment**: `.venv/bin/python` (ติดตั้งแพ็กเกจ Office/PDF/OCR ด้วย `uv` เรียบร้อย)
