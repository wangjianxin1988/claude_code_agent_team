# CLI-Anything 同步任务清单

**创建时间**: 2026-03-16 00:52  
**任务**: 将 CLI-Anything 配置同步给大力哥和小满

---

## 已完成的 CLI 项目

### 1. AList CLI ✅
- **位置**: `workspace/cli-builds/alist/`
- **状态**: 基础功能完成，测试 5/6 通过
- **命令**: mount, unmount, ls, upload, download, sync, config, status

### 2. SearXNG CLI ✅
- **位置**: `workspace/cli-builds/searxng/`
- **状态**: 基础功能完成
- **命令**: search, status

---

## 同步任务

### 给大力哥同步

- [ ] 复制 AList CLI 到大力哥技能目录
- [ ] 复制 SearXNG CLI 到大力哥技能目录
- [ ] 测试大力哥能否使用 CLI-Anything
- [ ] 配置大力哥使用 CLI-Anything 技能

### 给小满同步

- [ ] 复制 AList CLI 到小满技能目录
- [ ] 复制 SearXNG CLI 到小满技能目录
- [ ] 测试小满能否使用 CLI-Anything
- [ ] 配置小满使用 CLI-Anything 技能

---

## 同步命令

```bash
# 复制 AList CLI 给大力哥
robocopy workspace/cli-builds/alist/agent-harness agents/tech-implementer/skills/cli-alist /E

# 复制 SearXNG CLI 给大力哥
robocopy workspace/cli-builds/searxng/agent-harness agents/tech-implementer/skills/cli-searxng /E

# 复制 AList CLI 给小满
robocopy workspace/cli-builds/alist/agent-harness agents/customer-success/skills/cli-alist /E

# 复制 SearXNG CLI 给小满
robocopy workspace/cli-builds/searxng/agent-harness agents/customer-success/skills/cli-searxng /E
```

---

## 测试验证

同步后测试：
```bash
# 测试 AList CLI
alist status
alist ls /

# 测试 SearXNG CLI
searxng search "test query"
searxng status
```

---

**待完成** - 明天执行同步
