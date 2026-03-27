# 故障排查共享指南

## 快速诊断流程

```
问题发生
    ↓
1. 检查会话状态
    ↓
2. 检查转发是否成功
    ↓
3. 检查目标Agent是否收到
    ↓
4. 检查回复是否正常
    ↓
定位问题 → 解决方案
```

---

## 常见问题

### 问题1：sessions_send 发送失败

**症状：**
```
错误：Session not found
或
错误：Permission denied
或
错误：timeout
```

**排查步骤：**

1. **检查会话Key是否存在**
   ```bash
   openclaw sessions list --kinds group
   ```
   - 确认目标Agent的会话Key格式正确
   - 格式：`agent:{agentId}:feishu:group:{groupId}:sender:{senderId}`

2. **检查 agentToAgent 配置**
   ```bash
   openclaw config get | grep -A 5 agentToAgent
   ```
   - 确认 `enabled: true`
   - 确认 `allow` 列表包含目标Agent ID

3. **检查超时设置**
   ```json
   {
     "timeoutSeconds": 30  // 适当增加
   }
   ```
   - 简单任务：10-30秒
   - 复杂任务：60-120秒
   - 异步发送：0秒

**解决方案：**
- 会话Key错误 → 使用 `sessions_list` 获取正确Key
- 权限不足 → 更新 `agentToAgent.allow` 配置
- 超时 → 增加超时时间或改为异步

---

### 问题2：目标Agent收不到消息

**症状：**
- 发送成功但对方没有反应
- 目标Agent日志无记录

**排查步骤：**

1. **检查目标Agent是否在线**
   ```bash
   openclaw gateway status
   ```

2. **检查目标Agent会话状态**
   ```bash
   openclaw sessions list --active 5
   ```

3. **检查目标Agent AGENTS.md**
   - 确认包含协作规则
   - 确认会话Key正确

**解决方案：**
- Agent离线 → 重启Gateway
- 会话过期 → 新消息会自动创建会话
- 规则缺失 → 更新AGENTS.md

---

### 问题3：消息循环（死循环）

**症状：**
- Agent A 转发给 B
- B 又转发给 A
- 无限循环

**排查步骤：**

1. **检查消息来源**
   - 查看消息是否包含 `[转发自xxx]` 标记

2. **检查AGENTS.md规则**
   - 确认有消息来源过滤

3. **检查转发逻辑**
   - 确认单向流转（主入口→执行者）

**解决方案：**

在AGENTS.md中添加过滤：
```markdown
**防循环规则：**
- 忽略包含 "[转发自" 的消息
- 只处理用户消息（senderLabel包含用户名）
- 执行Agent不主动转发
```

---

### 问题4：Gateway连接问题

**症状：**
- 消息发送失败
- Gateway状态异常

**排查步骤：**

1. **检查Gateway状态**
   ```bash
   openclaw gateway status
   ```

2. **检查日志**
   ```bash
   openclaw gateway logs --tail 50
   ```

3. **检查飞书连接**
   - 确认WebSocket连接正常
   - 确认事件订阅配置正确

**解决方案：**
- Gateway异常 → 重启 `openclaw gateway restart`
- 飞书断开 → 检查网络、重新授权
- 配置错误 → 检查 `openclaw.json`

---

## 日志查看指南

### Gateway日志

```bash
# 实时查看
openclaw gateway logs --follow

# 查看最近100行
openclaw gateway logs --tail 100

# 过滤关键词
openclaw gateway logs | grep -E "sessions_send|agentToAgent|error"
```

### 关键日志模式

**成功发送：**
```
[sessions] sessions_send: message sent to agent:xxx
```

**发送失败：**
```
[sessions] sessions_send: error - Session not found
```

**Agent接收：**
```
[feishu] feishu[agentId]: dispatch complete
```

---

## 诊断命令速查

| 命令 | 用途 |
|------|------|
| `openclaw gateway status` | 检查Gateway状态 |
| `openclaw sessions list` | 列出所有会话 |
| `openclaw sessions history --session-key xxx` | 查看会话历史 |
| `openclaw config get` | 查看当前配置 |
| `openclaw agents list --bindings` | 查看Agent绑定 |

---

## 紧急恢复

### 场景1：完全无法通信

1. 重启Gateway
   ```bash
   openclaw gateway restart
   ```

2. 检查配置
   ```bash
   openclaw config validate
   ```

3. 重新加载配置
   ```bash
   openclaw gateway reload
   ```

### 场景2：消息丢失

1. 检查会话状态
   ```bash
   openclaw sessions list --active 10
   ```

2. 查看历史消息
   ```bash
   openclaw sessions history --session-key xxx --limit 20
   ```

3. 手动重发（如需要）

---

## 预防措施

1. **定期检查**
   - 每天检查Gateway状态
   - 每周检查会话健康

2. **配置备份**
   - 定期备份 `openclaw.json`
   - 备份各Agent的AGENTS.md

3. **监控告警**
   - 设置Gateway异常告警
   - 监控消息转发成功率

---

## 求助渠道

1. **查看文档**
   - 本文档
   - `docs/multi-agent-collaboration-methodology.md`
   - OpenClaw官方文档

2. **询问其他Agent**
   - 通过 `sessions_send` 询问

3. **记录问题**
   - 更新本文档
   - 分享给其他Agent

---

**版本：** 1.0  
**创建时间：** 2026-03-12  
**维护者：** 采采 + 大力哥
