# Third-Party Notices & Upstream Acknowledgments

This repository (`antigravity-skills-hub`) is an organized personal & cross-agent skills architecture built on the open **Agent Skills** specification (`agentskills.io`). The following open-source projects, standards, and libraries power specific skills in this vault.

---

## 1. Anthropic, PBC -- Document Processing, Skill Creator & MCP Builder

**Affects:** `Skills/docx/`, `Skills/xlsx/`, `Skills/powerpoint/`, `Skills/pdf/`, `Skills/create-skill/`, `Skills/mcp-builder/`

Derived from Anthropic's official open-source repository (`https://github.com/anthropics/skills`), including the November 2026 Office suite updates (`zipfile` handling, `apply_theme.js`, `slide_text.py`, `markitdown` guidance) and Apache 2.0 licensing migration.

> License: **Apache License 2.0** (see `LICENSE.txt` inside each skill directory).

---

## 2. Trail of Bits -- Security Review & Supply-Chain Auditing

**Affects:** `Skills/differential-review/`, `Skills/sharp-edges/`, `Skills/supply-chain-risk-auditor/`

Security auditing workflows and lockfile analysis scripts sourced from `https://github.com/trailofbits/skills`.

---

## 3. Expo Team -- React Native & Expo Skills

**Affects:** `Skills/expo-router/`, `Skills/expo-native-ui/`, `Skills/expo-upgrade/`, `Skills/eas-workflows/`

Official Expo SDK, Expo Router, native UI, and EAS CI/CD workflow skills sourced from `https://github.com/expo/skills` (MIT License).

---

## 4. Everything Claude Code (ECC) -- Engineering & Python/Database Workflows

**Affects:** `Skills/api-design/`, `Skills/backend-patterns/`, `Skills/codebase-onboarding/`, `Skills/database-migrations/`, `Skills/error-handling/`, `Skills/fastapi-backend/`, `Skills/git-workflow/`, `Skills/python-testing/`, `Skills/tdd-workflow/`, `Skills/agent-introspection-debugging/`, `Skills/agent-security-hardening/`, `Skills/orch-fix-defect/`

Sourced and adapted from `https://github.com/affaan-m/everything-claude-code` (MIT License).

---

## 5. Microsoft Playwright CLI

**Affects:** `Skills/playwright-cli/`

Browser automation skill and CLI workflows from `https://github.com/microsoft/playwright-cli` (v0.1.25+, Apache 2.0 License).

---

## 6. UI/UX Pro Max

**Affects:** `Skills/ui-ux-pro-max/`

Searchable local UI styles, palettes, typography pairings, and accessibility reasoning engine from `https://github.com/nextlevelbuilder/ui-ux-pro-max-skill` (MIT License).

---

## 7. Antigravity Plugins (Managed Externally via `agy plugin`)

The following upstream skill suites are installed natively as Antigravity plugins rather than duplicated in `Skills/` (avoiding priority shadowing):
- **Superpowers (`v7.0.2`)** -- `https://github.com/obra/superpowers` (MIT)
- **Obsidian Skills (`v1.2.3`)** -- `https://github.com/obsidianmd/obsidian-skills` (MIT)
- **Modern Web Guidance (`v1.0.2`)** -- Google `modern-web-guidance-plugin`
- **Supabase (`v0.1.17`)**, **Vercel (`v0.56.0`)**, **Context7 (`v1.0.1`)**, **Chrome DevTools (`v1.10.1`)**

---

## 8. Open-Source Libraries & References

- **Andrej Karpathy -- LLM Wiki Pattern**: `Skills/llm-wiki/`
- **Edward Tufte -- Visual Display of Quantitative Information**: `Skills/document-design/`
- **Python Libraries**: `python-docx`, `openpyxl`, `python-pptx`, `pypdf`, `pdfplumber`, `reportlab`, `Pillow`, `pyyaml`, `defusedxml`, `beautifulsoup4`, `pymupdf` (AGPL-3.0 for open-source use).
