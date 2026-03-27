---
name: browser-use-wrapper
description: Wrapper skill for browser-use CLI. Use when the user needs browser automation including navigating websites, filling forms, clicking buttons, taking screenshots, extracting data, or running AI-powered browser tasks. Triggers include "open a website", "fill out a form", "click a button", "take a screenshot", "scrape data", "run browser task", "AI browser automation", or any task requiring browser interaction via browser-use.
metadata:
  short-description: Browser automation via browser-use CLI with AI capabilities
  source: browser-use/browser-use
  version: 0.12.2
  type: wrapper
---

# Browser Use Wrapper

This skill wraps the `browser-use` CLI tool to provide automated browser automation through OpenClaw, including AI-powered browser tasks.

## Prerequisites

- `browser-use` must be installed at `C:\Users\Administrator\.openclaw\skills\browser-use`
- Python 3.11+ must be available
- `browser-use` Python package must be installed (`pip install -e .`)

## When To Use

Use this skill when the user needs to:
- Navigate to websites and interact with pages
- Fill forms and submit data
- Click buttons and links
- Take screenshots of web pages
- Extract data from web pages
- **Run AI-powered browser tasks** (unique feature)
- Use cloud browsers without local Chrome
- Sync browser profiles and cookies
- Create tunnels for local development
- Execute Python code in browser context

## Core Workflow

1. **Parse user intent** → Map to browser-use command
2. **Execute command** → Run `browser-use ...`
3. **Parse output** → Return structured result

## Command Mapping

### Navigation
```
User: "打开 https://example.com"
→ browser-use open "https://example.com"

User: "返回上一页"
→ browser-use back

User: "向下滚动"
→ browser-use scroll down

User: "滚动500像素"
→ browser-use scroll down --amount 500
```

### Page Inspection
```
User: "获取页面状态" / "查看元素"
→ browser-use state

User: "截图"
→ browser-use screenshot [path]

User: "全页截图"
→ browser-use screenshot --full [path]
```

### Element Interaction
```
User: "点击元素 5"
→ browser-use click 5

User: "在元素3输入 '文本'"
→ browser-use input 3 "文本"

User: "输入文本"
→ browser-use type "文本"

User: "按Enter键"
→ browser-use keys "Enter"

User: "选择元素5的 '选项'"
→ browser-use select 5 "选项"

User: "悬停元素5"
→ browser-use hover 5
```

### AI Agent Tasks (Unique Feature)
```
User: "搜索AI新闻并总结" / "run browser task"
→ browser-use -b remote run "搜索AI新闻并总结"

User: "去知乎搜索Python教程"
→ browser-use -b remote run "去知乎搜索Python教程，找出评分最高的3个"

User: "查看任务状态"
→ browser-use task status <task-id>
```

### Browser Modes
```
User: "使用Chromium模式"
→ browser-use --browser chromium open <url>

User: "使用真实Chrome"
→ browser-use --browser real open <url>

User: "使用云端浏览器"
→ browser-use --browser remote open <url>

User: "使用Profile"
→ browser-use --profile "Default" open <url>
```

### Profile & Cookies
```
User: "列出Chrome profiles"
→ browser-use -b real profile list

User: "同步profile到云端"
→ browser-use profile sync --from "Default"

User: "导出cookies"
→ browser-use cookies export <file>

User: "导入cookies"
→ browser-use cookies import <file>
```

### Tunnel (Local Development)
```
User: "创建隧道 端口3000"
→ browser-use tunnel 3000

User: "列出隧道"
→ browser-use tunnel list

User: "停止隧道"
→ browser-use tunnel stop <port>
```

### JavaScript & Python
```
User: "执行JS: document.title"
→ browser-use eval "document.title"

User: "执行Python代码"
→ browser-use python "print(browser.url)"

User: "查看Python变量"
→ browser-use python --vars
```

### Session Management
```
User: "列出会话"
→ browser-use sessions

User: "关闭当前会话"
→ browser-use close

User: "关闭所有会话"
→ browser-use close --all
```

## Multi-Step Workflows

### Form Filling Workflow
```
1. browser-use open <form-url>
2. browser-use state  (获取元素索引)
3. browser-use input 2 "value1"
4. browser-use input 3 "value2"
5. browser-use click 5
6. browser-use wait selector "h1"
7. browser-use state  (验证结果)
```

### AI Task Workflow
```
1. browser-use -b remote run "任务描述"
2. 获取 task-id
3. browser-use task status <task-id>  (轮询状态)
4. 获取结果
```

### Authenticated Browsing
```
1. browser-use -b real profile list  (选择profile)
2. browser-use --browser real --profile "Default" open <url>
3. browser-use state
```

### Local Dev with Tunnel
```
1. browser-use tunnel 3000  (获取公网URL)
2. browser-use -b remote open <tunnel-url>
3. browser-use state
```

## Output Parsing

### Success Patterns
- `mode: chromium`, `url: ...` → Navigation success
- `clicked: 5` → Click success
- `input: ...` → Input success
- `saved: ...` → Screenshot saved
- `task_id: ...` → AI task created

### Error Patterns
- `error:` → Command failed
- `Element not found` → Invalid index
- `Timeout` → Operation timed out

## Browser Modes Explained

| Mode | Command | Use Case |
|------|---------|----------|
| **chromium** | `--browser chromium` | Fast, isolated, headless (default) |
| **real** | `--browser real` | Use real Chrome with your login sessions |
| **remote** | `--browser remote` | Cloud browser, no local Chrome needed |

## AI Task Management

### Create Task
```bash
browser-use -b remote run "任务描述" --keep-alive
```

### Check Status
```bash
browser-use task status <task-id>
browser-use task status <task-id> -c  # 详细模式
```

### Stop Task
```bash
browser-use task stop <task-id>
browser-use session stop --all  # 停止所有
```

## Session Management

Always close when done:
```bash
browser-use close
# 或
browser-use close --all
```

## Security Considerations

- Cloud mode (`-b remote`) sends page content to cloud
- Use `--allowed-domain` to restrict navigation
- Profile sync may include sensitive cookies
- Tunnel exposes local service to public URL

## References

- Original skill: `skills/browser-use/`
- CLI docs: `skills/browser-use/skills/browser-use/SKILL.md`
- Examples: `skills/browser-use/examples/`
