# sessions-send-templates.md - 标准转发模板库

所有发给大力哥/小满的任务必须按以下模板格式填写，字段必须完整，不得遗漏。

---

## 模板 A：标准任务转发（大力哥/小满）

```
HANDOFF
from:        采采（Orchestrator）
to:          {大力哥/小满}
task_id:     {任务ID，如 TECH-001}
priority:    {high/medium/low}
summary:     {一句话描述任务，不超过50字}
context:     |
  {背景说明，包含前置条件和已知信息}

deadline:    {YYYY-MM-DD HH:MM（如：2026-03-24 18:00）}
deliver_to:  sessions_send 采采（Orchestrator）

done_when:   |
  1. {可测试的验收标准1}
  2. {可测试的验收标准2}

callback_topic: sessions_send 采采
```

**字段说明：**
- `from` — 发起的 Orchestrator
- `to` — 接收的 Agent（大力哥/小满）
- `task_id` — 任务唯一标识，格式：{类型}-{序号}，如 TECH-001
- `priority` — high（立即处理）/ medium（24h内）/ low（72h内）
- `summary` — 一句话任务描述，不超过50字
- `context` — 背景，包含：做了什么、为什么做、有什么已知条件
- `deadline` — 截止时间，格式 YYYY-MM-DD HH:MM，GMT+8
- `deliver_to` — 结果投递目标，固定：sessions_send 采采
- `done_when` — 可测试的验收标准，每一条必须是可验证的事实，不是模糊要求
- `callback_topic` — 固定：sessions_send 采采

---

## 模板 B：紧急任务转发（插队）

```
HANDOFF [URGENT]
from:        采采（Orchestrator）
to:          {Agent}
task_id:     {任务ID}
priority:    critical
summary:     {一句话描述}
context:     |
  {紧急原因和背景}

done_when:   |
  1. {可测试标准}
  
interrupt_reason: {为什么插队}
callback_topic: sessions_send 采采
```

---

## 模板 C：结果汇报

```
RESULT
task_id:     {任务ID}
status:      {completed/failed/blocked}
summary:     {结果一句话描述}
details:     |
  {详细结果说明}

delivered_to: 采采（sessions_send）
```

---

## 填写检查清单（发送前必查）

- [ ] from/to/task_id/priority 全部填写
- [ ] summary 不超过50字
- [ ] context 包含足够的背景信息
- [ ] **deadline 填写，格式正确（YYYY-MM-DD HH:MM）**
- [ ] **deliver_to 填写「sessions_send 采采」**
- [ ] done_when 每一条都是可测试标准
- [ ] callback_topic 填写「sessions_send 采采」
- [ ] 不填写或模糊的标准 → 立即打回重写

---

_Last updated: 2026-03-23 15:00（补全 deadline + deliver_to 字段）_
