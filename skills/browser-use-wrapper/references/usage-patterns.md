# Browser Use Wrapper - Usage Patterns

## Quick Start

### Open a Website
```bash
browser-use open https://example.com
```

### Take a Screenshot
```bash
browser-use open https://example.com
browser-use screenshot ./screenshot.png
```

### Fill a Form
```bash
browser-use open https://httpbin.org/forms/post
browser-use state
# Note the indices ([0], [1], etc.)
browser-use input 2 "John Doe"
browser-use input 3 "john@example.com"
browser-use click 5
```

## Common Patterns

### Pattern 1: AI-Powered Task
```bash
# Run AI task in cloud browser
browser-use -b remote run "Search for AI news on TechCrunch and summarize top 3 articles"

# Check task status
browser-use task status <task-id>

# View detailed progress
browser-use task status <task-id> -c
```

### Pattern 2: Real Chrome with Login
```bash
# List available profiles
browser-use -b real profile list

# Use profile with existing login
browser-use --browser real --profile "Default" open https://github.com
browser-use state
```

### Pattern 3: Cloud Browser (No Local Chrome)
```bash
# Use cloud browser without installing Chrome
browser-use --browser remote open https://example.com
browser-use screenshot
```

### Pattern 4: Local Dev with Tunnel
```bash
# Start your dev server (e.g., on port 3000)
npm run dev

# Create tunnel
browser-use tunnel 3000
# Returns: https://abc.trycloudflare.com

# Open in browser
browser-use --browser remote open https://abc.trycloudflare.com
```

### Pattern 5: Profile Sync (Local → Cloud)
```bash
# Sync local Chrome cookies to cloud
browser-use profile sync --from "Default" --domain github.com

# Use synced profile in cloud
browser-use -b remote --profile <id> open https://github.com
```

### Pattern 6: Execute JavaScript
```bash
browser-use open https://example.com
browser-use eval "document.title"
browser-use eval "document.querySelectorAll('h1').length"
```

### Pattern 7: Python in Browser Context
```bash
browser-use open https://example.com
browser-use python "x = 42"
browser-use python "print(x)"  # Outputs: 42
browser-use python "print(browser.url)"  # Access browser object
```

## Browser Modes

### Chromium Mode (Default)
```bash
browser-use --browser chromium open https://example.com
```
- Fast, headless, isolated
- No persistence between sessions

### Real Chrome Mode
```bash
browser-use --browser real open https://example.com
browser-use --browser real --profile "Default" open https://example.com
```
- Uses actual Chrome installation
- Can access your existing logins
- Profile persistence

### Remote Mode (Cloud)
```bash
browser-use --browser remote open https://example.com
```
- No local Chrome needed
- Requires API key
- Supports AI tasks

## AI Task Management

### Run Task
```bash
# Async (default)
browser-use -b remote run "Task description"

# Sync (wait for completion)
browser-use -b remote run "Task description" --wait

# With specific model
browser-use -b remote run "Task" --llm gpt-4o

# Keep session alive for follow-up tasks
browser-use -b remote run "Task 1" --keep-alive
browser-use -b remote run "Task 2" --session-id <id>
```

### Monitor Task
```bash
# List tasks
browser-use task list

# Check status
browser-use task status <task-id>

# Detailed view
browser-use task status <task-id> -c

# Last 5 steps only
browser-use task status <task-id> -c --last 5
```

### Session Management
```bash
# List cloud sessions
browser-use session list

# Get session details
browser-use session get <session-id>

# Stop session
browser-use session stop <session-id>
```

## Error Handling

### Common Errors

**Element not found**
- Check current state: `browser-use state`
- Element may need scrolling: `browser-use scroll down`

**Authentication required**
- For remote mode: set API key
- For real mode: check profile selection

**Timeout**
- Use explicit waits: `browser-use wait selector "h1"`
- Increase timeout in command

## Best Practices

1. **Always run `state` first** to see available elements
2. **Use indices** from state output for interactions
3. **Close sessions when done**: `browser-use close`
4. **For AI tasks**: use `--keep-alive` for multi-step workflows
5. **For local dev**: use tunnels to expose localhost
6. **For authentication**: sync profiles instead of re-logging
