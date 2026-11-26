# Speexx Technical Reference & Data Schemas

This reference documents the internal data structure, DOM selectors, and connection troubleshooting for Speexx courseware.

---

## 1. Connection & Session Diagnostics

### A. Active Port File Parsing
The active debugging port and WebSocket GUID reside in:
`~/Library/Application Support/Google/Chrome/DevToolsActivePort`

Example file format:
```text
9222
/devtools/browser/a08c15b0-9215-48b5-8d6f-46398dc9b0df
```
- Line 1: Port number (`9222`)
- Line 2: WebSocket debugger target path

### B. Common Errors and Resolutions
| Error Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| `Could not find DevToolsActivePort` | macOS sandbox/TCC blocks reading file | Grant `Files & Folders -> Google Chrome` permission in macOS System Settings. |
| `bootstrapTimedOut` | `codex-computer-use` daemon not running | Use `mcp_chrome_devtools_*` tools or Playwright CDP directly instead. |
| `Allow JavaScript from Apple Events is disabled` | AppleScript JS execution disabled | Avoid AppleScript. Use Chrome DevTools Protocol. |
| `context deadline exceeded (1m0s)` during script | Infinite `while` loop in DOM script | Replace unbound `while` loops with fixed-length `for` loops. |

---

## 2. DOM Selectors Dictionary

### Navigation & Level Overview
- Level Switcher / Level Badge: `button.packet-level-badge` or `button[name="A1"]`, `button[name="A2"]`
- Step / Module Link: `a[href*="/standard-packet/"]`
- Step Header Text: `h3` inside step link or `.packet-title`
- Start / Resume Button: `.action-button.start` or `a[href*="goBackTo="]`
- Exit Test Link: `a[href*="/exam/"]` or link containing `"การทดสอบระดับ"`

### Exercise Workspace
- Container: `#mainContent`
- Input Blanks: `input.answer.form-control`
- Draggable Tokens: `.drag-drop`
- Drop Targets / Placeholders: `.drag-drop-placeholder`
- Verify / Check Button: `.action-exercise-button.correct`
- Next Exercise Arrow / Button: `.action-exercise-button.next` or `.arrow-next`
- Microphone Record Trigger: `.action-exercise-button.record` or `.sr-record-button`
- Microphone Recording State: Indicator class `.is-recording` or `.recording-active`
- Speaker / Audio Prompt: `.action-exercise-button.listen` or `.audio-player-button`

---

## 3. Speexx REST Data Schema (`/exercises/{id}`)

When requesting exercise data via `fetch()` with `csrf` and `x-requested-with` headers, the returned JSON structure is as follows:

```json
{
  "content": {
    "header": {
      "type": "header",
      "words": [{ "type": "word", "$": "Title", "id": 12345 }]
    },
    "item": [
      {
        "type": "item",
        "list": [
          {
            "type": "text",
            "words": [{ "type": "word", "$": "I am", "id": 1001 }]
          },
          {
            "type": "dragDrop",
            "words": [{ "type": "word", "$": "going", "id": 1002 }]
          },
          {
            "type": "fillBlank",
            "solutions": ["going"]
          }
        ],
        "audioId": "a"
      }
    ],
    "extras": [
      {
        "type": "word",
        "$": "distractor_word",
        "id": 9999
      }
    ]
  }
}
```

### Key Schema Elements
1. **`item[i].list`**: Contains the sequence of sentence elements in order.
2. **`dragDrop` / `fillBlank`**: Identifies the exact target words for each blank slot.
3. **`extras`**: Identifies explicit distractors inserted by Speexx. Do NOT drag or match words listed under `extras`.
