---
name: agent-browser-wrapper
description: Wrapper skill for agent-browser CLI. Use when the user needs browser automation including navigating websites, filling forms, clicking buttons, taking screenshots, extracting data, testing web apps, or automating any browser task. Triggers include "open a website", "fill out a form", "click a button", "take a screenshot", "scrape data", "test web app", "login to a site", "automate browser", or any task requiring programmatic web interaction via agent-browser.
metadata:
  short-description: Browser automation via agent-browser CLI
  source: vercel-labs/agent-browser
  version: 0.19.0
  type: wrapper
---

# Agent Browser Wrapper

This skill wraps the `agent-browser` CLI tool to provide automated browser automation through OpenClaw.

## Prerequisites

- `agent-browser` must be installed at `C:\Users\Administrator\.openclaw\skills\agent-browser`
- Node.js and npm must be available
- Playwright browsers must be installed (`npx playwright install chromium`)

## When To Use

Use this skill when the user needs to:
- Navigate to websites and interact with pages
- Fill forms and submit data
- Click buttons and links
- Take screenshots of web pages
- Extract data from web pages
- Test web applications
- Automate browser-based workflows
- Perform authenticated browsing
- Compare page states (diff)
- Test mobile/responsive layouts

## Core Workflow

1. **Parse user intent** → Map to agent-browser command
2. **Execute command** → Run `npx agent-browser ...`
3. **Parse output** → Return structured result

## Command Mapping

### Navigation
```
User: "打开 https://example.com"
→ npx agent-browser open "https://example.com"

User: "关闭浏览器"
→ npx agent-browser close
```

### Page Inspection
```
User: "获取页面元素" / "snapshot"
→ npx agent-browser snapshot -i

User: "截图" / "screenshot"
→ npx agent-browser screenshot [path]

User: "全页截图"
→ npx agent-browser screenshot --full [path]

User: "带标注截图"
→ npx agent-browser screenshot --annotate [path]
```

### Element Interaction
```
User: "点击 @e1" / "click element e1"
→ npx agent-browser click "@e1"

User: "在 @e1 填写 '文本'"
→ npx agent-browser fill "@e1" "文本"

User: "选择 @e1 的 '选项'"
→ npx agent-browser select "@e1" "选项"

User: "勾选 @e1"
→ npx agent-browser check "@e1"
```

### Authentication
```
User: "保存 github 登录状态"
→ npx agent-browser auth save github --url https://github.com/login --username <user>

User: "使用 github 登录"
→ npx agent-browser auth login github

User: "保存状态到文件"
→ npx agent-browser state save ./auth.json

User: "从文件加载状态"
→ npx agent-browser state load ./auth.json
```

### Waiting
```
User: "等待页面加载完成"
→ npx agent-browser wait --load networkidle

User: "等待 @e1 出现"
→ npx agent-browser wait "@e1"

User: "等待2秒"
→ npx agent-browser wait 2000
```

### Viewport & Device
```
User: "设置视口 1920x1080"
→ npx agent-browser set viewport 1920 1080

User: "模拟 iPhone 14"
→ npx agent-browser set device "iPhone 14"
```

### Diff & Comparison
```
User: "对比页面变化"
→ npx agent-browser diff snapshot

User: "对比两个网页"
→ npx agent-browser diff url <url1> <url2>
```

## Multi-Step Workflows

### Form Filling Workflow
```
1. npx agent-browser open <form-url>
2. npx agent-browser wait --load networkidle
3. npx agent-browser snapshot -i  (获取 @refs)
4. npx agent-browser fill "@e1" "value1"
5. npx agent-browser fill "@e2" "value2"
6. npx agent-browser click "@submit"
7. npx agent-browser wait --load networkidle
8. npx agent-browser snapshot -i  (验证结果)
```

### Screenshot Workflow
```
1. npx agent-browser open <url>
2. npx agent-browser wait --load networkidle
3. npx agent-browser screenshot --full <path>
```

### Authenticated Browsing
```
1. npx agent-browser auth login <profile>  (或使用 --profile)
2. npx agent-browser open <protected-url>
3. npx agent-browser snapshot -i
```

## Output Parsing

### Success Patterns
- `[32m✓[0m` or `Done` → Command succeeded
- `Screenshot saved to ...` → Screenshot path
- `ref=e1`, `ref=e2` → Element references

### Error Patterns
- `Error:` → Command failed
- `TimeoutError` → Operation timed out
- `Element not found` → Invalid reference

## Session Management

Always close browser when done:
```bash
npx agent-browser close
```

## Security Considerations

- Use `--content-boundaries` for AI agent safety
- Use `AGENT_BROWSER_ALLOWED_DOMAINS` to restrict navigation
- Use `AGENT_BROWSER_ACTION_POLICY` for destructive action gating
- Encrypt state files with `AGENT_BROWSER_ENCRYPTION_KEY`

## References

- Original skill: `skills/agent-browser/`
- CLI docs: `skills/agent-browser/references/commands.md`
- Auth patterns: `skills/agent-browser/references/authentication.md`
