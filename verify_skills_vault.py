#!/usr/bin/env python3
"""
Verification Script for Centralized Obsidian Skills Vault Integration

Validates:
1. Every skill directory in Skills/ has a readable, non-empty SKILL.md.
2. Every SKILL.md has valid YAML frontmatter (name, description, aliases, category,
   tags with agent-skill & stage-1..stage-8) and "## Connected Skills".
3. Symlinks in ~/.gemini/config/skills and ~/.cursor/skills resolve cleanly.
4. Zero broken wikilinks across active markdown files (Skills/, Workflows/, Templates/, root).
5. Canvas Coverage: 01 - 🗺️ Skills Workflow.canvas contains valid nodes/edges for all active skills.
6. Graph Color Groups: .obsidian/graph.json defines color group for stage-8.
"""

import os
import sys
import re
import json
import yaml
import py_compile

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
LOCAL_VAULT = os.environ.get("SKILLS_VAULT_PATH", _SCRIPT_DIR)
LOCAL_SKILLS = os.path.join(LOCAL_VAULT, "Skills")

_icloud_env = os.environ.get("ICLOUD_SKILLS_PATH", "")
ICLOUD_VAULT = _icloud_env if _icloud_env else None
ICLOUD_SKILLS = os.path.join(ICLOUD_VAULT, "Skills") if ICLOUD_VAULT else None

GEMINI_SYMLINK = os.path.expanduser("~/.gemini/config/skills")
CURSOR_SKILLS_DIR = os.path.expanduser("~/.cursor/skills")

EXPECTED_CATEGORIES = {
    "01 - New Features & Business Logic",
    "02 - Bug Fixing & Defect Resolution",
    "03 - Database & Migrations",
    "04 - Web & Frontend",
    "05 - Security & Code Quality",
    "06 - Git, Commits & Release",
    "07 - Codebase Exploration & Tooling",
    "08 - Productivity & Office Documents",
}


def parse_frontmatter(content):
    if not content.startswith("---"):
        return None, "Does not start with ---"
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "First line is not ---"

    fm_lines = []
    end_idx = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
        fm_lines.append(lines[i])

    if end_idx == -1:
        return None, "Unclosed frontmatter"

    body = "\n".join(lines[end_idx + 1 :])
    yaml_text = "\n".join(fm_lines)
    try:
        data = yaml.safe_load(yaml_text)
        if not isinstance(data, dict):
            return None, "YAML frontmatter is not a dictionary"
        return data, body
    except Exception as e:
        return None, f"YAML Syntax Error: {e}"


def get_active_skills(skills_dir):
    return sorted(
        d
        for d in os.listdir(skills_dir)
        if not d.startswith(".") and os.path.isdir(os.path.join(skills_dir, d))
    )


def check_1_readable_skill_md():
    errors = []
    vaults_to_check = [("Local Vault", LOCAL_SKILLS)]
    if ICLOUD_SKILLS:
        vaults_to_check.append(("iCloud Mirror", ICLOUD_SKILLS))

    for vault_name, vault_skills in vaults_to_check:
        if not os.path.exists(vault_skills):
            errors.append(f"{vault_name} skills directory missing: {vault_skills}")
            continue

        skills = get_active_skills(vault_skills)
        if len(skills) < 40:
            errors.append(f"Unexpectedly low skill count in {vault_name}: found {len(skills)}")

        for s in skills:
            skill_dir = os.path.join(vault_skills, s)
            skill_md = os.path.join(skill_dir, "SKILL.md")
            if not os.path.isfile(skill_md):
                errors.append(f"Missing SKILL.md in {vault_name}: {skill_dir}")
            else:
                try:
                    with open(skill_md, "r", encoding="utf-8") as f:
                        data = f.read()
                    if len(data.strip()) == 0:
                        errors.append(f"Empty SKILL.md in {vault_name}: {skill_dir}")
                except Exception as e:
                    errors.append(f"Unreadable SKILL.md in {vault_name}: {skill_dir}: {e}")
    return errors


def check_2_frontmatter_and_connected():
    errors = []
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    skills = get_active_skills(primary_skills)
    for s in skills:
        skill_md = os.path.join(primary_skills, s, "SKILL.md")
        if not os.path.exists(skill_md):
            continue
        with open(skill_md, "r", encoding="utf-8") as f:
            content = f.read()

        fm, body = parse_frontmatter(content)
        if fm is None:
            errors.append(f"[{s}] Invalid frontmatter: {body}")
            continue

        for req_field in ["name", "description", "category", "tags", "aliases"]:
            if req_field not in fm or not fm[req_field]:
                errors.append(f"[{s}] Missing or empty required frontmatter field: {req_field}")

        category = fm.get("category")
        if category not in EXPECTED_CATEGORIES:
            errors.append(f"[{s}] Category '{category}' not in expected 8 categories")

        tags = fm.get("tags", [])
        if not isinstance(tags, list) or "agent-skill" not in tags:
            errors.append(f"[{s}] Tags must be a list containing 'agent-skill'")
        elif not any(str(t).startswith("stage-") for t in tags):
            errors.append(f"[{s}] Tags must contain a stage tag (e.g. stage-1..stage-8)")

        if "## Connected Skills" not in content and "## 🔗 Connected Skills" not in content:
            errors.append(f"[{s}] Missing '## Connected Skills' section")

    return errors


def check_3_parity():
    errors = []
    if not ICLOUD_VAULT:
        return errors

    def get_vault_files(base_dir):
        files_dict = {}
        for root, dirs, files in os.walk(base_dir):
            dirs[:] = [d for d in dirs if not d.startswith((".git", ".venv", "__pycache__"))]
            for f in files:
                if f == ".DS_Store" or f.startswith("workspace"):
                    continue
                full = os.path.join(root, f)
                rel = os.path.relpath(full, base_dir)
                files_dict[rel] = full
        return files_dict

    icloud_files = get_vault_files(ICLOUD_VAULT)
    local_files = get_vault_files(LOCAL_VAULT)

    diff = set(icloud_files.keys()) ^ set(local_files.keys())
    if diff:
        errors.append(f"Vault full-tree file set mismatch between iCloud and Local: {diff}")

    common = set(icloud_files.keys()) & set(local_files.keys())
    for rel in common:
        with open(icloud_files[rel], "rb") as f1, open(local_files[rel], "rb") as f2:
            if f1.read() != f2.read():
                errors.append(f"Content byte mismatch between iCloud and Local for: {rel}")

    return errors


def check_4_symlinks():
    errors = []
    is_ci = os.environ.get("CI") == "true" or os.environ.get("GITHUB_ACTIONS") == "true"
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    active_skills = get_active_skills(primary_skills)

    # Check Antigravity symlink
    if not os.path.islink(GEMINI_SYMLINK):
        if not (is_ci and not os.path.exists(os.path.dirname(GEMINI_SYMLINK))):
            errors.append(f"Gemini symlink is not a valid symlink: {GEMINI_SYMLINK}")
    else:
        target = os.path.realpath(GEMINI_SYMLINK)
        if not os.path.exists(target):
            errors.append(f"Gemini symlink target does not exist: {target}")
        else:
            for s in active_skills:
                if not os.path.isfile(os.path.join(GEMINI_SYMLINK, s, "SKILL.md")):
                    errors.append(f"Gemini symlink cannot access SKILL.md for {s}")

    # Check Cursor skills directory (either symlink or directory of per-skill symlinks)
    if not os.path.exists(CURSOR_SKILLS_DIR):
        if not (is_ci and not os.path.exists(os.path.dirname(CURSOR_SKILLS_DIR))):
            errors.append(f"Cursor skills path missing: {CURSOR_SKILLS_DIR}")
    else:
        for s in active_skills:
            if not os.path.isfile(os.path.join(CURSOR_SKILLS_DIR, s, "SKILL.md")):
                errors.append(f"Cursor skills cannot access SKILL.md for {s}")

    return errors


def check_5_wikilinks():
    errors = []
    primary_vault = ICLOUD_VAULT if ICLOUD_VAULT else LOCAL_VAULT
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    all_known_skills = set(get_active_skills(primary_skills))
    wikilink_pattern = re.compile(r"\[\[([^\]]+)\]\]")

    skip_prefixes = ("Archive" + os.sep, "Skills-Cursor" + os.sep, ".venv" + os.sep, ".git" + os.sep)
    all_md_files = []
    for root, dirs, fnames in os.walk(primary_vault):
        dirs[:] = [d for d in dirs if d not in {"Archive", "Skills-Cursor", ".venv", ".git", "node_modules"}]
        for fn in fnames:
            if fn.endswith(".md"):
                full = os.path.join(root, fn)
                rel = os.path.relpath(full, primary_vault)
                if not rel.startswith(skip_prefixes):
                    all_md_files.append(full)

    for fp in all_md_files:
        rel = os.path.relpath(fp, primary_vault)
        with open(fp, "r", encoding="utf-8") as f:
            content = f.read()

        content_no_code = re.sub(r"```.*?```", "", content, flags=re.DOTALL)
        content_no_code = re.sub(r"`[^`\n]+`", "", content_no_code)
        matches = wikilink_pattern.findall(content_no_code)
        for m in matches:
            target = m.split("|")[0].strip().split("#")[0].strip()
            if not target:
                continue

            resolved = False
            if target.startswith("Skills/"):
                parts = target.split("/")
                if len(parts) >= 2 and parts[1] in all_known_skills:
                    resolved = True
            elif target in all_known_skills:
                resolved = True
            elif os.path.exists(os.path.join(primary_vault, target)) or os.path.exists(
                os.path.join(primary_vault, target + ".md")
            ):
                resolved = True
            if not resolved:
                errors.append(f"[{rel}] Broken wikilink: [[{m}]] -> target '{target}' cannot be resolved")

    return errors


def check_6_canvas_coverage():
    errors = []
    primary_vault = ICLOUD_VAULT if ICLOUD_VAULT else LOCAL_VAULT
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    active_skills = get_active_skills(primary_skills)
    canvas_path = os.path.join(primary_vault, "01 - 🗺️ Skills Workflow.canvas")
    if not os.path.isfile(canvas_path):
        return [f"Canvas file missing: {canvas_path}"]

    try:
        with open(canvas_path, "r", encoding="utf-8") as f:
            canvas_data = json.load(f)
    except Exception as e:
        return [f"Failed to parse canvas JSON: {e}"]

    nodes = canvas_data.get("nodes", [])
    edges = canvas_data.get("edges", [])
    node_ids = set(n.get("id") for n in nodes)

    canvas_file_skills = set()
    for n in nodes:
        if n.get("type") == "file":
            filepath = n.get("file", "")
            full_path = os.path.join(primary_vault, filepath)
            if not os.path.isfile(full_path):
                errors.append(f"Canvas node '{n.get('id')}' references non-existent file: {filepath}")
            if filepath.startswith("Skills/") and filepath.endswith("/SKILL.md"):
                canvas_file_skills.add(filepath.split("/")[1])

    for s in active_skills:
        if s not in canvas_file_skills:
            errors.append(f"Active skill '{s}' is missing as a node in 01 - 🗺️ Skills Workflow.canvas")

    seen_edge_ids = set()
    for e in edges:
        eid = e.get("id")
        if eid in seen_edge_ids:
            errors.append(f"Duplicate edge ID: {eid}")
        seen_edge_ids.add(eid)
        if e.get("fromNode") not in node_ids:
            errors.append(f"Edge '{eid}' references non-existent fromNode: {e.get('fromNode')}")
        if e.get("toNode") not in node_ids:
            errors.append(f"Edge '{eid}' references non-existent toNode: {e.get('toNode')}")

    return errors


def check_7_graph_color_groups():
    errors = []
    primary_vault = ICLOUD_VAULT if ICLOUD_VAULT else LOCAL_VAULT
    graph_path = os.path.join(primary_vault, ".obsidian", "graph.json")
    if not os.path.isfile(graph_path):
        return [f"graph.json missing: {graph_path}"]

    try:
        with open(graph_path, "r", encoding="utf-8") as f:
            graph_data = json.load(f)
    except Exception as e:
        return [f"Failed to parse graph.json: {e}"]

    queries = [cg.get("query", "") for cg in graph_data.get("colorGroups", [])]
    if not any("stage-8" in q for q in queries):
        errors.append("graph.json missing color group for tag:#stage-8")

    return errors


def check_8_python_syntax():
    errors = []
    primary_vault = ICLOUD_VAULT if ICLOUD_VAULT else LOCAL_VAULT
    for root, dirs, files in os.walk(primary_vault):
        dirs[:] = [d for d in dirs if d not in {".git", ".venv", "__pycache__", "node_modules"}]
        for fn in files:
            if fn.endswith(".py"):
                fp = os.path.join(root, fn)
                try:
                    py_compile.compile(fp, doraise=True)
                except Exception as e:
                    errors.append(f"Syntax error in {os.path.relpath(fp, primary_vault)}: {e}")
    return errors


def check_9_dashboard_coverage():
    errors = []
    primary_vault = ICLOUD_VAULT if ICLOUD_VAULT else LOCAL_VAULT
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    dashboard_path = os.path.join(primary_vault, "00 - 🧭 Skills Dashboard.md")
    if not os.path.isfile(dashboard_path):
        return [f"Dashboard missing: {dashboard_path}"]

    with open(dashboard_path, "r", encoding="utf-8") as f:
        dash_text = f.read()

    for s in get_active_skills(primary_skills):
        if f"Skills/{s}/SKILL" not in dash_text:
            errors.append(f"Active skill '{s}' is missing from 00 - 🧭 Skills Dashboard.md")
    return errors


def main():
    primary_skills = ICLOUD_SKILLS if ICLOUD_SKILLS else LOCAL_SKILLS
    count = len(get_active_skills(primary_skills)) if os.path.exists(primary_skills) else 0
    print("=========================================")
    print("RUNNING OBSIDIAN SKILLS VAULT VERIFICATION")
    print("=========================================")

    tests = [
        (f"1. Readable SKILL.md in all directories ({count} active skills)", check_1_readable_skill_md),
        ("2. Valid YAML frontmatter & Connected Skills", check_2_frontmatter_and_connected),
        ("3. Parity iCloud vs Local Mirror (optional)", check_3_parity),
        ("4. Symlinks in ~/.gemini and ~/.cursor", check_4_symlinks),
        ("5. Zero broken wikilinks across active vault", check_5_wikilinks),
        (f"6. Canvas Coverage (all {count} active skills in workflow)", check_6_canvas_coverage),
        ("7. Graph Color Groups (Stage 8 in graph.json)", check_7_graph_color_groups),
        ("8. Python Scripts Syntax (py_compile)", check_8_python_syntax),
        (f"9. Dashboard Coverage (all {count} active skills indexed)", check_9_dashboard_coverage),
    ]

    all_passed = True
    total_errors = 0
    for title, func in tests:
        print(f"\n--- Checking: {title} ---")
        errs = func()
        if errs:
            all_passed = False
            total_errors += len(errs)
            print(f"[FAIL] ({len(errs)} issues):")
            for e in errs[:10]:
                print(f"  - {e}")
            if len(errs) > 10:
                print(f"  ... and {len(errs) - 10} more.")
        else:
            print("[PASS]")

    print("\n=========================================")
    if all_passed:
        print("[PASS] ALL VERIFICATION CHECKS PASSED PERFECTLY!")
        print("=========================================")
        sys.exit(0)
    else:
        print(f"[FAIL] VERIFICATION FAILED: {total_errors} total errors found.")
        print("=========================================")
        sys.exit(1)


if __name__ == "__main__":
    main()
