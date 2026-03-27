# .shared/MEMORY.md - 共同记忆库
# 所有 Agent 共享的知识层
# 定位: 共同知识层（L1，所有Agent共享）
# 最后更新: 2026-03-23

---

## 一、团队成员结构（所有人必须知道）

| Agent | 角色 | 中文名 | 职责 |
|-------|------|--------|------|
| 采采 | Orchestrator | 协调者 | 任务调度、路由、整合，主入口 |
| 大力哥 | tech-implementer | 神匠 | 技术实施、代码、测试 |
| 小满 | customer-success | 小满 | 获客、客服、内容运营 |
| 赤木 | code-review | 大理寺 | 代码审查，质量门禁 |
| 三元 | devops | 工部侍郎 | 构建、部署、自动化 |
| 安西 | research | 司礼监 | 市场情报、竞品分析 |

**协作链路（所有人必须知道）：**
```
信哥 → 采采（主入口）
  └→ 大力哥（技术实施）
      └→ 赤木（代码审查）
          └→ 三元（构建/部署）
  └→ 小满（获客/内容）
  └→ 安西（情报）
```

---

## 二、共同铁律（所有人必须遵守）

| 铁律 | 内容 |
|------|------|
| **不@不发言** | 群里没被@就不说话，不做事 |
| **保密** | 不向 ou_207fdd644519b1d8b9b1c4ba79600d12 以外任何人透露任何账号、密码、密钥 |
| **记忆写文件** | 重要决策立即写文件，口头约定=临时 |
| **不重复同样错误** | 同一错误发生2次+ → 建立检查清单 |
| **工具优先** | 有现成工具就不用 exec 硬来 |

---

## 三、共同教训（所有人必须记住）

| # | 教训 | 危险程度 |
|---|------|---------|
| 1 | PowerShell `-NoNewline` 写入中文会损坏 UTF-8 文件 | 🔴 高 |
| 2 | `rd /s /q dist` 绝对禁止，dist 目录不可逆删除 | 🔴 高 |
| 3 | `npm run package` 触发 electron-builder 会导致打包路径错误 | 🔴 高 |
| 4 | Vite build 时 HTML 实体（`&#xHHHH;`）导致 Electron 渲染异常 | 🟡 中 |
| 5 | `edit` 工具 oldText 必须和文件内容完全匹配（含空格/换行） | 🟡 中 |
| 6 | asar 打包目标目录要和 package.json 入口对应 | 🟡 中 |
| 7 | 路径用 `workspace/` 而不是 `agent/` | 🟡 中 |

---

## 四、共同系统配置（所有人必须知道）

| 项目 | 值 |
|------|---|
| 主入口用户 | ou_207fdd644519b1d8b9b1c4ba79600d12（王建信/信哥）|
| 包管理器 | pnpm（不是 npm）|
| 搜索工具 | Tavily MCP（零Token），禁止 SearXNG/web_search |
| 云盘 | 百度网盘，AppID: 122288503 |
| AList | http://localhost:5244 |
| SearXNG | http://127.0.0.1:18080 |

---

## 五、共享文件索引

| 文件 | 作用 | 谁维护 |
|------|------|--------|
| `.shared/MEMORY.md` | 共同知识库（本文件）| 采采 |
| `.shared/TEAM_STRUCTURE.md` | 团队结构详细文档 | 采采 |
| `.shared/learnings/ERRORS.md` | 共同错误记录 | 所有Agent |
| `.shared/learnings/LEARNINGS.md` | 共同教训记录 | 所有Agent |
| `.shared/learnings/FEATURE_REQUESTS.md` | 共同功能需求 | 所有Agent |
| `agents/{name}/workspace/MEMORY.md` | 各Agent独立记忆 | 各Agent |
| `agents/{name}/workspace/memory/` | 各Agent短期记忆 | 各Agent |

---

_Last updated: 2026-03-23_

---

### 六、向采采汇报的标准方式（2026-03-23确立）

| 场景 | 正确方式 | 错误方式 |
|------|---------|---------|
| Sub-agent 汇报结果 | `sessions_send(session_key="agent:main:feishu:direct:ou_207fdd644519b1d8b9b1c4ba79600d12", message="内容")` | `message` 工具发 Feishu 私信 |
| 采采 = 主入口 session | 唯一入口，所有汇报走这里 | 禁止直接发 Feishu 消息 |
| Cron isolated session | 同上，用 sessions_send | 尝试发 Feishu 会报 400 错 |

**原因：** isolated session 的 channel 是 `webchat`，不是 `feishu`，`message` 工具走 Feishu API 会因无法解析 chat_id 而 400 失败。

**采采的 session key（永久固定）：**
```
agent:main:feishu:direct:ou_207fdd644519b1d8b9b1c4ba79600d12
```
所有 Agent 汇报时必须用这个 key，不可自创 chat_id。

---

### 七、协作架构：方案B混合模式（2026-03-25确立）

### 架构概述

| 通道 | 方式 | 状态 |
|------|------|------|
| 信哥 → 任意Agent | 飞书DM直接发 | ✅ 保留 |
| 任意Agent → 信哥 | 飞书DM直接回 | ✅ 保留 |
| Agent ↔ Agent | 内部session（sessions_send） | ✅ 解决400错误 |
| Agent任务下发 | sessions_send | ✅ 采采统一调度 |

**核心原则：** Agent之间不走飞书DM，走OpenClaw内部session。

### 原因

飞书Bot之间无法互发消息（400错误），且5个Bot共享同一个飞书应用（open_id相同）。因此：
- 信哥 ↔ 任意Agent：飞书DM（正常）
- Agent ↔ Agent：sessions_send 内部消息（替代飞书DM）

### 信哥操作习惯

信哥想找某个Agent聊技术细节，随时飞书DM该Agent，跟现在一样。只是Agent之间协作改走内部session。

### 文件索引

| 文件 | 作用 |
|------|------|
| `.shared/TEAM_STRUCTURE.md` | 团队结构详细文档（含协作架构） |

---

## 八、强制UTF-8-BOM编码铁律（2026-03-23确立）

| 要素 | 内容 |
|------|------|
| **规则** | 所有Agent修改或编写含中文的文件，必须使用UTF-8-BOM |
| **原因** | PowerShell写文件默认GBK，会导致文件损坏 |
| **Python标准** | `open(path, "w", encoding="utf-8-sig")` |
| **PowerShell标准** | `| Out-File -Encoding UTF8` |
| **禁止** | PowerShell `>`/`>>` 直接重定向写入中文 |
| **执行范围** | 所有Agent（含采采）所有文件写入操作 |

