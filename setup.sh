#!/usr/bin/env bash
# antigravity-skills-hub -- setup.sh
# Modular installer for macOS and Linux
set -euo pipefail

RED='\033[0;31m'; GREEN='\033[0;32m'; YELLOW='\033[1;33m'
BLUE='\033[0;34m'; CYAN='\033[0;36m'; BOLD='\033[1m'; RESET='\033[0m'

log()   { echo -e "${CYAN}[setup]${RESET} $*"; }
ok()    { echo -e "${GREEN}[  OK  ]${RESET} $*"; }
warn()  { echo -e "${YELLOW}[ WARN ]${RESET} $*"; }
error() { echo -e "${RED}[ ERR  ]${RESET} $*" >&2; exit 1; }

VAULT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$VAULT_DIR/Skills"
CURSOR_ONLY_DIR="$VAULT_DIR/Skills-Cursor"

if [[ ! -d "$SKILLS_DIR" ]]; then
    error "Skills directory not found at: $SKILLS_DIR"
fi

SKILL_COUNT=$(find "$SKILLS_DIR" -mindepth 1 -maxdepth 1 -type d ! -name '.*' | wc -l | tr -d ' ')

MODE="all"
TARGET_ARG=""
INSTALL_DEPS=true

while [[ $# -gt 0 ]]; do
    case "$1" in
        --list|-l)
            MODE="list"
            shift
            ;;
        --skill|-s)
            MODE="single"
            TARGET_ARG="${2:-}"
            if [[ -z "$TARGET_ARG" ]]; then error "Missing argument for --skill <name>"; fi
            if [[ ! -d "$SKILLS_DIR/$TARGET_ARG" ]]; then
                error "Skill '$TARGET_ARG' not found in $SKILLS_DIR."
            fi
            shift 2
            ;;
        --stage)
            MODE="stage"
            TARGET_ARG="${2:-}"
            if [[ -z "$TARGET_ARG" ]]; then error "Missing argument for --stage <1-8>"; fi
            if ! [[ "$TARGET_ARG" =~ ^[1-8]$ ]]; then
                error "Invalid stage '$TARGET_ARG'. Specify 1-8."
            fi
            shift 2
            ;;
        --no-deps)
            INSTALL_DEPS=false
            shift
            ;;
        --help|-h)
            echo -e "${BOLD}Antigravity Skills Hub Installer${RESET}"
            echo "Usage: ./setup.sh [OPTIONS]"
            echo "  (none)              Link all $SKILL_COUNT Antigravity skills + Cursor skills"
            echo "  --list, -l          List skills by SDLC stage"
            echo "  --skill, -s <name>  Link a specific skill"
            echo "  --stage <1-8>       Link skills for one SDLC stage"
            echo "  --no-deps           Skip Python .venv dependency install"
            exit 0
            ;;
        *)
            error "Unknown option: $1"
            ;;
    esac
done

if [[ "$MODE" == "list" ]]; then
    echo -e "${BOLD}${BLUE}Antigravity Skills Hub -- Catalog (${SKILL_COUNT} Active Skills)${RESET}\n"
    python3 -c "
import os, yaml
s_dir = '$SKILLS_DIR'
skills = sorted([d for d in os.listdir(s_dir) if os.path.isdir(os.path.join(s_dir, d)) and not d.startswith('.')])
by_cat = {}
for s in skills:
    f = os.path.join(s_dir, s, 'SKILL.md')
    cat = 'Uncategorized'
    if os.path.exists(f):
        with open(f) as fh:
            parts = fh.read().split('---', 2)
            if len(parts) >= 3:
                try:
                    cat = yaml.safe_load(parts[1]).get('category', 'Uncategorized')
                except Exception:
                    pass
    by_cat.setdefault(cat, []).append(s)
for c in sorted(by_cat.keys()):
    print(f'[{c}] ({len(by_cat[c])} skills)')
    for s in by_cat[c]:
        print(f'  - {s}')
    print()
"
    exit 0
fi

log "Vault root: $VAULT_DIR"
log "Active skills: $SKILL_COUNT"

git -C "$VAULT_DIR" config core.precomposeunicode true 2>/dev/null || true
git -C "$VAULT_DIR" config core.quotepath false 2>/dev/null || true

# 1. Link Antigravity -> Skills/ only (clean, zero Cursor bloat)
GEMINI_SKILLS="$HOME/.gemini/config/skills"
mkdir -p "$(dirname "$GEMINI_SKILLS")"
if [[ "$MODE" == "all" ]]; then
    if [[ -L "$GEMINI_SKILLS" ]]; then
        ln -sfn "$SKILLS_DIR" "$GEMINI_SKILLS"
        ok "Google Antigravity symlink verified -> $GEMINI_SKILLS"
    elif [[ -d "$GEMINI_SKILLS" ]]; then
        mv "$GEMINI_SKILLS" "${GEMINI_SKILLS}.backup.$(date +%s)"
        ln -s "$SKILLS_DIR" "$GEMINI_SKILLS"
        ok "Google Antigravity symlink created -> $GEMINI_SKILLS"
    else
        ln -s "$SKILLS_DIR" "$GEMINI_SKILLS"
        ok "Google Antigravity symlink created -> $GEMINI_SKILLS"
    fi
fi

# 2. Link Cursor -> directory of symlinks combining Skills/ + Skills-Cursor/
CURSOR_SKILLS="$HOME/.cursor/skills"
if [[ "$MODE" == "all" ]]; then
    if [[ -L "$CURSOR_SKILLS" ]]; then
        rm -f "$CURSOR_SKILLS"
    fi
    mkdir -p "$CURSOR_SKILLS"
    # Prune dangling symlinks
    find "$CURSOR_SKILLS" -maxdepth 1 -type l ! -exec test -e {} \; -delete 2>/dev/null || true
    for dir in "$SKILLS_DIR"/* "$CURSOR_ONLY_DIR"/*; do
        if [[ -d "$dir" ]]; then
            name="$(basename "$dir")"
            ln -sfn "$dir" "$CURSOR_SKILLS/$name"
        fi
    done
    ok "Cursor IDE skills directory synced (Skills + Skills-Cursor) -> $CURSOR_SKILLS"
fi

# 3. Python dependencies inside Vault .venv
if [[ "$INSTALL_DEPS" == true ]]; then
    log "Installing Python dependencies into $VAULT_DIR/.venv..."
    if command -v uv &>/dev/null; then
        [[ -d "$VAULT_DIR/.venv" ]] || uv venv "$VAULT_DIR/.venv" --python python3
        uv pip install --python "$VAULT_DIR/.venv/bin/python" -r "$VAULT_DIR/requirements.txt"
        ok "Dependencies installed in .venv via uv"
    else
        python3 -m pip install -r "$VAULT_DIR/requirements.txt" || warn "pip install had warnings"
    fi
fi

# 4. Run verification
log "Running vault verification..."
PYTHON_BIN="$VAULT_DIR/.venv/bin/python"
[[ -x "$PYTHON_BIN" ]] || PYTHON_BIN="python3"
"$PYTHON_BIN" "$VAULT_DIR/verify_skills_vault.py"
