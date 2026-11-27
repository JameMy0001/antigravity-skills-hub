---
name: review-security
description: Security review workflow for PRs, diffs, APIs, and agent codebases. Coordinates differential security review, fail-open insecure defaults checks, sharp-edges API audits, dependency supply-chain checks, and threat modeling.
aliases:
  - review-security
  - security-audit
  - appsec-review
category: "05 - Security & Code Quality"
tags:
  - agent-skill
  - quality-security
  - security
  - appsec
  - stage-5
---

# Security Review Orchestrator

Perform evidence-backed security reviews on repository code, PR diffs, configurations, and dependencies directly in the active session (or with explicit subagent delegation when requested by the user).

---

## Review Pipeline (Execute by Risk Surface)

0. **Audit Context Building** (for unfamiliar codebases or multi-module security reviews):
   - Load `audit-context-building` (`Skills/audit-context-building/SKILL.md`) to map function invariants, implicit assumptions (`nothing found`), and call-chain dependencies *before* vulnerability hunting.
1. **Differential PR / Branch Review** (for diffs, commits, PRs):
   - Load `differential-review` (`Skills/differential-review/SKILL.md`) to classify risk by auth/crypto/data/external calls, trace git blame history, compute caller blast radius, and verify test coverage of modified paths.
2. **Insecure Defaults & Fail-Open Audit** (for configs, auth, crypto, environment handling):
   - Check for hardcoded/fallback secrets (`JWT_SECRET || 'dev'`), permissive CORS (`*` with credentials), fail-open catch blocks that allow auth on error, debug flags left on in production, and weak cryptographic primitives (`MD5`, `SHA1`, `Math.random()`).
3. **API & Config Footguns**:
   - Load `sharp-edges` (`Skills/sharp-edges/SKILL.md`) to detect error-prone APIs or unsafe developer defaults.
4. **Dependency Supply-Chain Risk** (when `package.json`, lockfiles, or `pyproject.toml` changed):
   - Load `supply-chain-risk-auditor` (`Skills/supply-chain-risk-auditor/SKILL.md`) to inspect advisories, install scripts, and unmaintained dependencies.
5. **Trust Boundary & Agent Runtime Checks**:
   - Load `determine_threat_model` (`Skills/determine_threat_model/SKILL.md`) for system-wide entry points.
   - Load `agent-security-hardening` (`Skills/agent-security-hardening/SKILL.md`) when auditing AI agents, MCP servers, or tool gateways.
6. **Variant Analysis & Static Gate** (after confirming a vulnerability or when SonarQube is connected):
   - Load `variant-analysis` (`Skills/variant-analysis/SKILL.md`) to hunt for all sibling manifestations across the repository using iterative ripgrep/Semgrep/CodeQL sweeps.
   - When SonarQube is available, pair with `sonarqube` plugin (`sonar-analyze`, `sonar-triage-dependency-risks`, `sonar-quality-gate`).

---

## Output Format

Report verified findings only (with exact `file:line` references and concrete exploit/failure conditions):

| Severity | Location | Finding | Remediation |
| :--- | :--- | :--- | :--- |
| 🔴 Critical / 🟡 Warning / 🟢 Info | `path/to/file:line` | Concrete defect and impact | Minimal surgical fix |

If no findings exist within the inspected scope, explicitly state what files/diffs were checked and any remaining unverified surfaces.

---

## Connected Skills

- [[Skills/audit-context-building/SKILL|audit-context-building]] -- Invariant and assumption mapping before vulnerability hunting
- [[Skills/differential-review/SKILL|differential-review]] -- Risk-first PR/diff security review
- [[Skills/variant-analysis/SKILL|variant-analysis]] -- Cross-codebase variant hunting with ripgrep/Semgrep/CodeQL
- [[Skills/sharp-edges/SKILL|sharp-edges]] -- API & configuration footgun analysis
- [[Skills/supply-chain-risk-auditor/SKILL|supply-chain-risk-auditor]] -- Lockfile & dependency risk audit
- [[Skills/agent-security-hardening/SKILL|agent-security-hardening]] -- Agent runtime & untrusted input hardening
- [[Skills/determine_threat_model/SKILL|determine_threat_model]] -- Threat modeling & trust boundaries
