# Agent Browser Wrapper - Usage Patterns

## Quick Start

### Open a Website
```bash
npx agent-browser open https://example.com
```

### Take a Screenshot
```bash
npx agent-browser open https://example.com
npx agent-browser wait --load networkidle
npx agent-browser screenshot ./screenshot.png
```

### Fill a Form
```bash
npx agent-browser open https://httpbin.org/forms/post
npx agent-browser snapshot -i
# Note the refs (@e1, @e2, etc.)
npx agent-browser fill "@e1" "John Doe"
npx agent-browser fill "@e2" "john@example.com"
npx agent-browser click "@e5"
```

## Common Patterns

### Pattern 1: Screenshot with Annotation
```bash
npx agent-browser open https://example.com
npx agent-browser screenshot --annotate ./annotated.png
# Screenshot includes numbered labels for each interactive element
```

### Pattern 2: Authenticated Session
```bash
# Save credentials once
echo "mypassword" | npx agent-browser auth save myapp \
  --url https://app.example.com/login \
  --username myuser \
  --password-stdin

# Login using saved profile
npx agent-browser auth login myapp
npx agent-browser open https://app.example.com/dashboard
```

### Pattern 3: State Persistence
```bash
# First session: login and save state
npx agent-browser open https://app.example.com/login
npx agent-browser fill "@e1" "user"
npx agent-browser fill "@e2" "pass"
npx agent-browser click "@e3"
npx agent-browser state save ./auth.json

# Future sessions: restore state
npx agent-browser state load ./auth.json
npx agent-browser open https://app.example.com/dashboard
```

### Pattern 4: Mobile Testing
```bash
npx agent-browser set device "iPhone 14"
npx agent-browser open https://example.com
npx agent-browser screenshot ./mobile.png
```

### Pattern 5: Visual Regression Testing
```bash
# Baseline
npx agent-browser open https://example.com
npx agent-browser screenshot --full ./baseline.png

# After changes
npx agent-browser open https://example.com
npx agent-browser diff screenshot --baseline ./baseline.png
```

### Pattern 6: Data Extraction
```bash
npx agent-browser open https://example.com/products
npx agent-browser snapshot -i --json
npx agent-browser get text "@e5"
```

## Error Handling

### Common Errors

**Element not found**
- Check if ref is still valid (page may have changed)
- Re-run `snapshot -i` to get fresh refs

**Timeout**
- Use `wait --load networkidle` after navigation
- Increase timeout with `AGENT_BROWSER_DEFAULT_TIMEOUT`

**Session expired**
- Re-run `auth login` or reload state file

## Best Practices

1. **Always use refs** (`@e1`, `@e2`) instead of CSS selectors when possible
2. **Re-snapshot after navigation** - refs are invalidated on page change
3. **Close browser when done** - `npx agent-browser close`
4. **Use session names** for parallel automation - `--session-name mytask`
5. **Enable content boundaries** for AI safety - `AGENT_BROWSER_CONTENT_BOUNDARIES=1`
