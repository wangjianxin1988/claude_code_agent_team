# Agent 协作共享机制库

## 概述

本文档是 OpenClaw 多Agent协作的**共享机制库**，供所有Agent共用。

**设计原则：**
- 一份共享，避免复制多份
- 统一规则，防止不同步
- 按需引用，灵活适配

**创建时间：** 2026-03-12  
**维护者：** 采采（大U）+ 大力哥（技术实施官）  
**位置：** `~/.openclaw/workspace/.shared/`

---

## 快速开始

### 1. 在 AGENTS.md 中引用共享机制

```markdown
## 🤝 Agent协作规则

**引用共享机制：** `~/.openclaw/workspace/.shared/agent-collaboration-rules.md`

**本Agent角色：** [主入口/执行者/其他]

**协作对象：**
- [Agent名称] - [职责] - 会话Key: [key]

**个性化补充：**
[本Agent特有的协作规则]
```

### 2. 引用方式

**方式A：直接引用（推荐）**
```markdown
参见共享机制：[Agent协作共享规则](../.shared/agent-collaboration-rules.md)
```

**方式B：关键内容摘录**
```markdown
**核心规则（来自共享机制）：**
- 规则1
- 规则2

**本Agent补充：**
- 补充规则1
```

---

## 共享文档清单

| 文档 | 用途 | 位置 |
|------|------|------|
| `agent-collaboration-rules.md` | 协作规则模板 | `.shared/` |
| `sessions-send-template.md` | 转发消息模板 | `.shared/` |
| `troubleshooting-guide.md` | 故障排查指南 | `.shared/` |
| `multi-agent-methodology.md` | 完整方法论 | `docs/` |

---

## 核心共享规则

### 规则1：角色定义

**主入口Agent（Coordinator）**
- 接收所有群聊消息
- 分析并分配任务
- 整合回复用户
- 对外唯一接口

**执行Agent（Executor）**
- 接收主入口转发
- 专注执行任务
- 回复执行结果
- 不直接对外

### 规则2：通信协议

**标准转发格式：**
```
【任务转发】用户@主入口：{原始消息}

需求分析：{分析结果}
任务类型：{类型}
执行要求：{要求}
```

**标准回复格式：**
```
【任务完成】

任务：{描述}
执行结果：{详细结果}
输出：{代码/配置/结果}
```

### 规则3：会话Key格式

```
agent:{agentId}:feishu:group:{groupId}:sender:{senderId}
```

**获取方法：**
```bash
openclaw sessions list --kinds group
```

### 规则4：工具使用

**sessions_send 参数：**
```json
{
  "sessionKey": "agent:xxx",
  "message": "消息内容",
  "timeoutSeconds": 30  // 0=异步，>0=等待回复
}
```

### 规则5：防循环机制

**必须实现：**
1. 检查消息来源（忽略Agent消息）
2. 添加转发标记（`[转发自xxx]`）
3. 单向流转（主入口→执行者）

### 规则6：技能安装标准流程

**新Agent技能安装必须通过 Registry，禁止直接 git clone**

#### 6.1 安装来源优先级（强制）

```
第1优先：OpenClaw Registry (skills.sh)
   └─ 命令：npx skills add owner/repo@skill
   └─ 来源：GitHub 仓库

第2优先：ClawHub Registry
   └─ 命令：clawhub install skill-name
   └─ 来源：ClawHub 官方 Registry

第3优先：SkillHub (备选)
   └─ 命令：skillhub install skill-name
   └─ 来源：腾讯 SkillHub
```

#### 6.2 正确 vs 错误

| ❌ 错误方式 | ✅ 正确方式 |
|------------|------------|
| `git clone github.com/xxx/skill` | `npx skills add owner/repo@skill` |
| 手动复制文件 | `clawhub install skill-name` |
| 直接下载 zip | `skillhub install skill-name` |

#### 6.3 安装步骤

**Step 1: 搜索技能**
```bash
npx skills search <关键词>
# 或
clawhub search <关键词>
```

**Step 2: 安装技能**
```bash
# 方式A：通过 Registry（推荐）
npx skills add owner/repo@skill-name

# 方式B：通过 ClawHub
clawhub install skill-name --verify
```

**Step 3: 验证安装**
```bash
# 检查技能目录
ls ~/.openclaw/skills/<skill-name>/

# 查看 SKILL.md
cat ~/.openclaw/skills/<skill-name>/SKILL.md
```

#### 6.4 批量安装脚本模板

```bash
#!/bin/bash
# install-skills.sh - 新Agent技能批量安装

SKILLS=(
  "charon-fan/agent-playbook@self-improving-agent"
  "openclaw/skill-vetter"
  "openclaw/find-skills"
  # ... 其他技能
)

for skill in "${SKILLS[@]}"; do
  echo "Installing: $skill"
  npx skills add "$skill" --force || echo "Failed: $skill"
done
```

#### 6.5 常见问题

**Q: 提示 "Rate limit exceeded"**
A: 等待1-2分钟后重试，或切换到其他 Registry

**Q: 找不到技能**
A: 使用 `npx skills search <关键词>` 搜索正确的 skill ID

**Q: 安装后找不到 SKILL.md**
A: 检查安装路径 `~/.openclaw/skills/<skill-name>/`

**Q: 技能安装成功但无法使用**
A: 重启 Gateway 或检查 `agents.allowedSkills` 配置

---

## 个性化配置指南

### 主入口Agent配置

```markdown
## 🤝 Agent协作规则

**引用：** 参见共享机制 `agent-collaboration-rules.md`

**本Agent角色：** 主入口Agent（Coordinator）

**协作对象：**
| Agent | 职责 | 会话Key |
|-------|------|---------|
| 大力哥 | 技术实施 | `agent:tech-implementer:...` |
| [其他] | [职责] | `agent:xxx:...` |

**任务分配规则：**
| 场景 | 处理方式 |
|------|---------|
| 纯咨询 | 自己处理，直接回复 |
| 技术任务 | 转发大力哥，整合回复 |
| 复杂项目 | 分析后分工，协调执行 |

**个性化补充：**
- [本Agent特有的规则]
```

### 执行Agent配置

```markdown
## 🤝 Agent协作规则

**引用：** 参见共享机制 `agent-collaboration-rules.md`

**本Agent角色：** 执行Agent（Executor）

**主入口Agent：**
- 名称：采采
- 会话Key：`agent:main:...`

**执行范围：**
- 代码生成
- 配置实施
- 技术任务

**个性化补充：**
- [本Agent特有的规则]
```

---

## 更新与同步

### 共享机制更新流程

1. **提出变更** - 任一Agent发现需要更新
2. **协商确认** - 相关Agent讨论确认
3. **统一更新** - 主入口Agent更新共享文档
4. **通知同步** - 通知所有Agent查看更新

### 版本管理

```
.shared/
├── agent-collaboration-rules.md      # 当前版本
├── agent-collaboration-rules.v1.md   # 历史版本
└── CHANGELOG.md                      # 变更记录
```

---

## 使用示例

### 示例1：新增一个执行Agent

**步骤：**
1. 复制 `agent-collaboration-rules.md` 中的执行Agent模板
2. 填入新Agent信息（名称、职责、会话Key）
3. 添加到主入口Agent的协作对象列表
4. 更新 `agentToAgent.allow` 配置
5. 重启Gateway

### 示例2：修改转发规则

**步骤：**
1. 在共享文档中修改规则
2. 通知所有相关Agent
3. 各Agent更新个性化配置
4. 测试验证

---

## 注意事项

1. **共享文档只读** - 各Agent不要直接修改共享文档
2. **个性化在AGENTS.md** - 特有规则写在各自AGENTS.md
3. **及时同步** - 共享机制更新后及时查看
4. **版本一致** - 确保引用的是最新版本

---

## 参考

- 完整方法论：`docs/multi-agent-collaboration-methodology.md`
- 飞书配置：`docs/feishu-multi-agent-setup.md`
- OpenClaw文档：https://docs.openclaw.ai

---

**状态：** ✅ 已验证，可投入生产使用  
**最后更新：** 2026-03-12

---

## 新模块工作流（2026-03-18）

### 4个核心模块

| 模块 | 文件 | 作用 |
|------|------|------|
| 任务封装 | task_envelope.py | 标准化任务格式，记录传递轨迹 |
| 统一返回 | unified_return.py | 强制所有结果返回给协调者 |
| 任务队列 | task_queue.py | 支持多任务并行处理 |
| 共享状态 | shared_state.py | 所有Agent共享上下文 |

### 使用方法

```python
from .shared.workflow import get_workflow

workflow = get_workflow()

# 1. 分发任务
task_data = workflow.dispatch(
    user_id="ou_xxx",
    message="帮我修复Bug",
    agent="tech-implementer"
)

# 2. 发送任务给Agent
sessions_send(sessionKey="agent:tech-xxx", message=task_data["message"])

# 3. Agent完成后的回调
workflow.complete(task_id, "完成结果", "大力哥")

# 4. 统一回复用户
reply = workflow.format_reply(task_id)
```

### 解决的问题

- ✅ 信息传递混乱 → Task Envelope 标准化封装
- ✅ 双头回复 → Unified Return 统一出口
- ✅ 无法多任务 → Task Queue 并行队列
- ✅ 信息不一致 → Shared State 共享状态
