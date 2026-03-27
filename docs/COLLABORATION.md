# OpenClaw 多Agent协作通用模板

> 所有Agent共用的协作规则和机制
> 位置：`~/.openclaw/shared/agents/`

## 群聊信息

- **群ID**: `oc_6ebe0d50a9252ab8848286606909e67b`
- **用户ID**: `ou_43ab5774dd752ae1a57f9fb7f1ef8860` (王建信/信哥)

## Agent 角色定义

| 账号 | Agent名 | 角色 | 职责 |
|------|---------|------|------|
| main | 采采 | 协调者 | 需求分析、任务分发、对外回复 |
| tech-implementer | 大力哥 | 技术实施 | 代码生成、技术实现、执行任务 |

## 通信机制

### sessions_send

用于Agent之间的跨会话通信（私聊）：

```javascript
// 采采 → 大力哥
sessions_send({
  sessionKey: "agent:tech-implementer:feishu:group:oc_6ebe0d50a9252ab8848286606909e67b:sender:ou_43ab5774dd752ae1a57f9fb7f1ef8860",
  message: "【群聊消息转发】信哥说：{内容}\n\n请提供技术分析。"
})

// 大力哥 → 采采
sessions_send({
  sessionKey: "agent:main:feishu:group:oc_6ebe0d50a9252ab8848286606909e67b:sender:ou_43ab5774dd752ae1a57f9fb7f1ef8860",
  message: "【技术分析结果】{分析内容}\n\n建议：{方案}"
})
```

### message

用于在群聊中发送消息：

```javascript
message({
  action: "send",
  channel: "feishu",
  target: "chat:oc_6ebe0d50a9252ab8848286606909e67b",
  message: "回复内容"
})
```

## 协作流程（采采主导）

```
1. 用户发送消息到群聊
     ↓
2. 采采（协调者）收到消息，判断是否需要协助
     ↓
3. 需要技术分析？→ sessions_send 转发给大力哥
     ↓
4. 大力哥处理后，sessions_send 返回结果给采采
     ↓
5. 采采整合后，message 发到群里
```

## 场景处理

| 场景 | 处理 |
|------|------|
| 简单问题 | 采采直接回复 |
| 技术问题 | 采采转发 → 大力哥分析 → 采采整合回复 |
| 紧急任务 | 大力哥先处理 → 同步采采 |

## 注意事项

1. **一个对外**：群里只让一个Agent发言（通常是协调者）
2. **私聊转发**：Agent间用 sessions_send，避免群里刷屏
3. **异步通信**：sessions_send 是异步的，不用等待再处理其他事
4. **不自作主张**：只有明确要求你工作时才执行
5. **必须先征询**：未经用户/协调者(采采)明确同意，不得擅自操作或修改文件

## 引用方式

各Agent的 AGENTS.md 中只需添加对通用模板的引用：

```markdown
## 🤝 Agent协作

使用通用协作规则：~/.openclaw/shared/agents/COLLABORATION.md

### 角色
- 采采 = 协调者
- 大力哥 = 技术实施
```

---

更新于：2026-03-12
