---
name: enterprise-multi-agent-system
description: Architecture, governance, and operational standards for enterprise-grade multi-agent systems (21 agents, 7 divisions) running on Gemini 4 and Antigravity model tiering.
aliases:
  - enterprise-multi-agent-system
  - corporate-ai-team
  - enterprise-agents
  - multi-agent-governance
category: "01 - New Features & Business Logic"
tags:
  - agent-skill
  - multi-agent
  - enterprise-architecture
  - governance
  - stage-1
---

# Enterprise Multi-Agent System Architecture (21-Agent Standard)

This skill governs the structure, separation of duties, communication bus, and operational protocols for a public-company grade AI Agent organization.

---

## 1. Core Model Configuration (Adaptive Tiering)

Agents operate on Antigravity's tiered Gemini 4 / High-Effort architecture:
- **Orchestrator & Complex Reasoning**: Highest-capability Gemini reasoning model with `Effort: High` / `XHigh` for architectural design, security sign-off, and multi-step planning.
- **High-Throughput Execution & Verification**: Fast Gemini Flash-class model (`Effort: Medium/High`) for parallel search, lint/verification passes, and bounded subagent tasks.
- **Context Capacity**: 1M+ tokens per agent with progressive skill loading (`SKILL.md`).

---

## 2. Seven Corporate Divisions & Separation of Duties

```mermaid
flowchart TD
    subgraph G_EXEC ["01. Executive & Governance Division"]
        COA["Chief Orchestrator Agent (COA)"]
        GRC["Governance, Risk & Compliance Agent"]
        STRAT["Strategic Planning & OKRs Agent"]
        COA --- GRC
        COA --- STRAT
    end

    subgraph G_TECH ["02. Technology & Engineering Division"]
        ARCH["Enterprise Architect Agent"]
        DEV["Lead Software Engineer Agent"]
        QA["QA & Reliability Agent"]
        OPS["DevOps & Platform Agent"]
        ARCH --> DEV
        DEV --> QA
        QA --> OPS
    end

    subgraph G_SEC ["03. Cybersecurity & Data Protection Division"]
        SECOPS["SecOps & Threat Hunting Agent"]
        PRIVACY["Data Privacy & IAM Agent (PDPA/GDPR)"]
    end

    subgraph G_PROD ["04. Product & Customer Experience Division"]
        PM["Product Manager Agent"]
        UX["UI/UX Research & Design Agent"]
        CX["Customer Experience & Support Agent"]
        PM --> UX
        PM --> CX
    end

    subgraph G_MKT ["05. Marketing & Corporate Comms Division"]
        MKT_INTEL["Market Intelligence Agent"]
        PR["Corporate Branding & PR Agent"]
        GROWTH["Performance Marketing Agent"]
        MKT_INTEL --> GROWTH
        MKT_INTEL --> PR
    end

    subgraph G_SALES ["06. Commercial & Business Development Division"]
        LEAD["Lead Qualification Agent"]
        PROPOSAL["RFP & Enterprise Proposal Agent"]
        PARTNER["Strategic Partnership Agent"]
        LEAD --> PROPOSAL
        PROPOSAL --> PARTNER
    end

    subgraph G_FIN ["07. Finance, Accounting & Legal Division"]
        FPA["FP&A & Treasury Agent"]
        IR["Investor Relations & Disclosure Agent"]
        LEGAL["Corporate Legal Counsel Agent"]
    end

    COA ==> ARCH
    COA ==> SECOPS
    COA ==> PM
    COA ==> MKT_INTEL
    COA ==> LEAD
    COA ==> FPA
    GRC -. Gatekeeper .- LEGAL
    GRC -. Gatekeeper .- SECOPS
```

---

## 3. Separation of Duties Matrix

1. **Creator vs. Approver Isolation**:
   - Dev agents (`Lead Software Engineer`) cannot approve their own code into production; sign-off requires `QA & Reliability` and `SecOps`.
   - Business proposal authors (`RFP & Proposal Agent`) cannot commit pricing without `FP&A & Treasury` verification.
   - Content and PR drafts cannot be published externally without `Corporate Branding & PR` and `Legal Counsel` review.

2. **Mandatory Human-in-the-Loop (HITL) Checkpoints**:
   - Financial disbursements or capital expenditure decisions.
   - Public disclosures to the Stock Exchange (SEC/SET filings).
   - Legally binding contracts and NDAs.
   - External press statements and brand-defining announcements.

---

## 4. Communication & Shared State Architecture

- **Blackboard Pattern**: Agents communicate asynchronously through an enterprise-grade state machine and event bus (or Antigravity Swarm board when explicitly invoked via `/swarm`).
- **Audit Trails**: Every artifact, proposal, PR, and diff contains deterministic metadata:
  `[AGENT_NAME] [TIMESTAMP] [INPUT_HASH] [OUTPUT_HASH] [PASS/FAIL]`
- **Single-Agent Fallback**: Unless subagent dispatch is explicitly ordered by the user, orchestration executes deterministically within the primary controller thread to conserve resources.

---

## 5. Anti-Bloat Skill Ingestion Standard

Every agent pulls skills from the Obsidian Vault (`~/.gemini/config/skills/`) following the 4-Tier Gate:
1. **Ephemerality Test**: Exclude one-off glitches; include only reproducible system invariants.
2. **Deduplication**: Synthesize overlapping skills into existing domain packages.
3. **Rule of 10**: Cap each agent at a maximum of 10 active operational heuristics.
4. **Token Density**: Maintain under 250 tokens per rule in `Condition-Action` format.

---

## Connected Skills

- [[Skills/agent-security-hardening/SKILL|agent-security-hardening]] -- Harden tool gateways, untrusted content, and credential boundaries
- [[Skills/skill-evolution/SKILL|skill-evolution]] -- 4-tier anti-bloat skill evolution standard
- [[Skills/determine_threat_model/SKILL|determine_threat_model]] -- Threat modeling across agent divisions
