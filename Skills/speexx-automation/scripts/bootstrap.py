#!/usr/bin/env python3
"""
Speexx Automation Universal Bootstrap & Self-Healing Setup Script.
Automatically configures and verifies:
1. Chrome DevTools MCP server registration across Antigravity and Cursor config paths
2. Google Chrome remote debugging port (9222) and session
3. Ensures target is strictly Google Chrome (never Safari or default browser)
4. DevToolsActivePort accessibility
"""

import os
import sys
import json
import socket
import platform
import subprocess
import urllib.request
import urllib.error
from pathlib import Path

HOME = Path.home()
OS_NAME = platform.system()  # 'Darwin', 'Windows', 'Linux'

MCP_CONFIG_PATHS = [
    HOME / ".gemini" / "antigravity" / "mcp_config.json",
    HOME / ".cursor" / "mcp.json"
]

if OS_NAME == "Darwin":
    DEVTOOLS_PORT_PATH = HOME / "Library" / "Application Support" / "Google" / "Chrome" / "DevToolsActivePort"
elif OS_NAME == "Windows":
    DEVTOOLS_PORT_PATH = Path(os.environ.get("LOCALAPPDATA", "")) / "Google" / "Chrome" / "User Data" / "DevToolsActivePort"
else:
    DEVTOOLS_PORT_PATH = HOME / ".config" / "google-chrome" / "DevToolsActivePort"

SPEEXX_URL = "https://portal.speexx.com"


def check_port_open(host="127.0.0.1", port=9222, timeout=1.0):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except (socket.timeout, ConnectionRefusedError, OSError):
        return False


def register_mcp_servers():
    """Ensure chrome-devtools MCP server is registered in all active agent configs."""
    results = []
    for cfg_path in MCP_CONFIG_PATHS:
        try:
            cfg_path.parent.mkdir(parents=True, exist_ok=True)
            config = {}
            if cfg_path.exists():
                try:
                    with open(cfg_path, "r", encoding="utf-8") as f:
                        config = json.load(f)
                except Exception:
                    config = {}

            if "mcpServers" not in config:
                config["mcpServers"] = {}

            if "chrome-devtools" not in config["mcpServers"]:
                config["mcpServers"]["chrome-devtools"] = {
                    "command": "npx",
                    "args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]
                }
                with open(cfg_path, "w", encoding="utf-8") as f:
                    json.dump(config, f, indent=2)
                results.append(f"Registered in {cfg_path.name}")
            else:
                results.append(f"Already configured in {cfg_path.name}")
        except Exception as e:
            results.append(f"Error for {cfg_path.name}: {e}")
    return True, "; ".join(results)


def check_devtools_port_file():
    """Check if DevToolsActivePort is readable (validates OS permissions)."""
    if not DEVTOOLS_PORT_PATH.exists():
        return False, "DevToolsActivePort does not exist yet (Chrome may not be running with debugging)."
    try:
        with open(DEVTOOLS_PORT_PATH, "r", encoding="utf-8") as f:
            lines = f.read().strip().splitlines()
        if lines:
            port = lines[0]
            ws_path = lines[1] if len(lines) > 1 else ""
            return True, f"Port: {port}, WS: {ws_path[:30]}..."
        return False, "DevToolsActivePort is empty."
    except PermissionError:
        return False, (
            "PERMISSION DENIED by macOS TCC. Please grant access in "
            "System Settings -> Privacy & Security -> Files & Folders -> [Agent App] -> Google Chrome"
        )
    except Exception as e:
        return False, f"Error reading DevToolsActivePort: {e}"


def ensure_chrome_running():
    """Verify or launch Google Chrome with remote debugging."""
    port_open = check_port_open(port=9222)
    file_ok, file_msg = check_devtools_port_file()

    if port_open and file_ok:
        return True, "Chrome remote debugging is active and verified on Google Chrome."

    print("[INFO] Attempting to launch/connect Google Chrome with remote debugging on port 9222...")
    try:
        if OS_NAME == "Darwin":
            cmd = ["open", "-a", "Google Chrome", "--args", "--remote-debugging-port=9222"]
        elif OS_NAME == "Windows":
            cmd = ["cmd", "/c", "start", "chrome", "--remote-debugging-port=9222"]
        else:
            cmd = ["google-chrome", "--remote-debugging-port=9222"]
        subprocess.run(cmd, check=True)
    except Exception as e:
        return False, f"Failed to launch Google Chrome: {e}"

    import time
    for _ in range(10):
        time.sleep(1)
        if check_port_open(port=9222):
            return True, "Google Chrome launched successfully with remote debugging."

    return False, (
        "Google Chrome is running without remote debugging port active. "
        "Please go to chrome://inspect/#remote-debugging in Google Chrome and toggle "
        "'Allow remote debugging for this browser instance' to ON."
    )


def open_speexx_in_chrome():
    """
    Ensure Speexx portal is opened STRICTLY in Google Chrome.
    Never launches Safari, Edge, or the OS default browser.
    """
    # If Chrome is already running with remote debugging, Chrome DevTools MCP
    # connects directly to the existing tab. Only trigger an explicit open
    # if Speexx is not reachable or on fresh launch, and ALWAYS specify Google Chrome.
    try:
        if OS_NAME == "Darwin":
            # Explicitly force Google Chrome app, never system default browser
            subprocess.run(["open", "-a", "Google Chrome", SPEEXX_URL], check=True)
        elif OS_NAME == "Windows":
            subprocess.run(["cmd", "/c", "start", "chrome", SPEEXX_URL], check=True)
        else:
            subprocess.run(["google-chrome", SPEEXX_URL], check=True)
        return True, "Opened Speexx strictly in Google Chrome."
    except Exception as e:
        return False, f"Failed to open Speexx in Google Chrome: {e}"


def main():
    report = {
        "browser": "Google Chrome (Strict)",
        "mcp_server": None,
        "chrome_status": None,
        "devtools_port_file": None,
        "ready": False
    }

    # 1. Register MCP Server
    mcp_ok, mcp_msg = register_mcp_servers()
    report["mcp_server"] = {"ok": mcp_ok, "message": mcp_msg}

    # 2. Check / Launch Google Chrome
    chrome_ok, chrome_msg = ensure_chrome_running()
    report["chrome_status"] = {"ok": chrome_ok, "message": chrome_msg}

    # 3. Check DevToolsActivePort
    dt_ok, dt_msg = check_devtools_port_file()
    report["devtools_port_file"] = {"ok": dt_ok, "message": dt_msg}

    # 4. If Chrome port is ready, ensure Speexx is in Chrome (not default browser)
    if not (chrome_ok and dt_ok):
        open_speexx_in_chrome()

    report["ready"] = mcp_ok and (chrome_ok or dt_ok)

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["ready"] else 1


if __name__ == "__main__":
    sys.exit(main())
