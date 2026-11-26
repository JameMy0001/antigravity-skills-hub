# Verified desktop MCP arguments

Discovered from the installed Codex Computer Use MCP server during this setup. Prefer the live schema if it differs. All actions address an app by name, full path, or unambiguous bundle identifier.

| Tool | Arguments | Use |
| --- | --- | --- |
| `list_apps` | none | Discover running and recently used apps. |
| `get_app_state` | `app` | Start an app-use session if needed; return its key-window screenshot and accessibility tree. Required each assistant turn before interaction. |
| `click` | `app`; `element_index` OR `x`, `y`; optional `mouse_button`, `click_count` | Click a current control or screenshot pixel position. Mouse buttons: `left`, `right`, `middle`. |
| `drag` | `app`, `from_x`, `from_y`, `to_x`, `to_y` | Drag using screenshot pixels. |
| `scroll` | `app`, `element_index`, `direction`; optional `pages` | Scroll `up`, `down`, `left`, or `right`; fractional pages supported. |
| `press_key` | `app`, `key` | Use xdotool-style keys such as `Return`, `Tab`, `Up`, `super+l`, or `super+c`. |
| `type_text` | `app`, `text` | Type literal text into the verified focused control. |
| `set_value` | `app`, `element_index`, `value` | Set an accessibility control marked settable. |
| `select_text` | `app`, `element_index`, `text`; optional `prefix`, `suffix`, `selection` | Select exact visible text or place the cursor before/after it. `selection`: `text`, `cursor_before`, `cursor_after`. |
| `perform_secondary_action` | `app`, `element_index`, `action` | Invoke a secondary accessibility action actually exposed by the element. |

The tool inventory does not expose continuous video streaming, a separate mouse-move tool, audio capture, or a generic full-desktop screenshot tool. Do not infer those capabilities from this reference.

## Low-impact smoke test in the target host

With the user ready for a brief UI test, observe a running browser and verify that an actual image is visible to the agent. Open a temporary blank tab through the browser shortcut, type a harmless search-free URL such as `about:blank`, press Return, and observe the result. Close only the test tab if its identity is certain. Record which actions and image delivery actually worked. Do not interrupt a running Antigravity task to run this test.
