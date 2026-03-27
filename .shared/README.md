# 共享机制库索引

## 共享任务清单

> 所有 Agent 共享的唯一任务来源，位于：
> `C:\Users\Administrator\.openclaw\workspace\.shared\SHARED_TASKS.md`
>
> **每次会话启动时必须读取此文件，了解当前任务状态。**

---

## 位置
`~/.openclaw/workspace/.shared/`

## 文档清单

| 文档 | 用途 | 适用对象 |
|------|------|---------|
| `agent-collaboration-rules.md` | 协作规则、角色定义、通信协议 | 所有Agent |
| `sessions-send-templates.md` | 转发消息模板 | 所有Agent |
| `troubleshooting-guide.md` | 故障排查指南 | 所有Agent |
| `SHARED_TASKS.md` | 共享任务清单 | 所有Agent |

## 使用方法

### 在 AGENTS.md 中引用

```markdown
## 🤝 Agent协作规则

**引用共享机制：** `~/.openclaw/workspace/.shared/agent-collaboration-rules.md`

**本Agent角色：** [主入口/执行者/其他]

**个性化补充：**
[本Agent特有的规则]
```

### 快速链接

- **协作规则：** [agent-collaboration-rules.md](./agent-collaboration-rules.md)
- **消息模板：** [sessions-send-templates.md](./sessions-send-templates.md)
- **故障排查：** [troubleshooting-guide.md](./troubleshooting-guide.md)
- **共享任务清单：** [SHARED_TASKS.md](./SHARED_TASKS.md)（指向 `~/.openclaw/workspace/.shared/SHARED_TASKS.md`）

## 更新记录

| 日期 | 变更 |
|------|------|
| 2026-03-12 | 创建共享机制库，包含协作规则、模板、故障排查指南 |
| 2026-03-20 | 新增 SHARED_TASKS.md 共享任务清单 |

---

**维护者：** 采采 + 大力哥
**最后更新：** 2026-03-20
