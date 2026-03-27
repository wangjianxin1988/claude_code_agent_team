# MEMORY.md - 大力哥的长期记忆库
# 定位: L2 技术实施层
# 最后更新: 2026-03-23

---

## 一、核心原则（工程铁律）

| 原则 | 说明 | 来源 |
|------|------|------|
| **workspace 是唯一正确路径** | OpenClaw 读 `workspace/`，不读 `agent/` | 2026-03-19 教训 |
| **pnpm 禁止 npm/yarn** | 包管理器只用 pnpm | 规范 |
| **dist 目录绝对禁止 rd /s /q** | 误删 dist 是不可接受的操作 | 2026-03-21 教训 |
| **electron-builder 单独执行** | 不走 `npm run package`，会导致路径错误 | 2026-03-21 教训 |
| **HTML 实体用标准 UTF-8** | Vite build 时源码 HTML 实体导致 Electron 渲染异常 | 2026-03-21 教训 |
| **先验证后交付** | CCR → 执行 → 验证 → 汇报 | 铁律 |
| **Diff 摘要不可省** | 每条改动写 +X/-X，不只说"改好了" | 铁律 |

---

## 二、技术栈偏好

| 类别 | 工具 | 说明 |
|------|------|------|
| 前端 | React, Vue, Phaser | 游戏用 Phaser，工具用 React/Vue |
| 后端 | Node.js, Python | 脚本用 Python，工具用 Node.js |
| 构建 | Vite + electron-builder | HTML 实体必须用标准 UTF-8 |
| AI/ML | OpenClaw 生态 + TuriX | 本地 AI 自动化 |
| DevOps | Docker | 容器化优先 |

---

## 三、常用工具速查

| 工具 | 用途 | 优先级 |
|------|------|--------|
| `exec` | Shell/Python/Node.js 执行 | 必用 |
| `sessions_spawn` | 启动独立 Agent | 备用 |
| `sessions_send` | 任务下达/结果回收 | 必用 |
| `clean-code-review` skill | CCR 强制检查 | 强制 |
| `memory_search` | 语义检索（依赖 Ollama） | 必用 |
| `gateway config.patch` | 配置修改（注意限流） | 慎用，间隔5秒 |
| `memory_search` | 历史检索 | 参考 |

---

## 四、关键教训（.learnings/ 精华）

### asar 打包
- `npm run rebuild` 不存在，正确：先 `npm run build` 再 `npm run package`
- `asar pack dist` 只打包 dist 目录，asar 目标目录要和 package.json 的入口对应
- `asar pack .` 打包整个项目目录，asar 内部路径 = `dist/main/index.js`

### HTML 实体
- Vite build 时源码中的 HTML 实体（`&#xHHHH;`）导致 Electron 渲染异常
- 解决：替换成标准 UTF-8 字符
- 源码可能有 Latin-1 NBSP（0xA0），也会被 Vite 错误构建

### OpenClaw 配置
- `edit` 工具 oldText 必须和文件内容完全匹配（含空格/换行）
- memory_search 返回 disabled=true 时表示无法检索，直接告知用户

---

## 五、项目状态

| 项目 | 状态 | 备注 |
|------|------|------|
| 微信小游戏.exe | ✅ 已完成 | asar/HTML实体/签名三处均已修复 |
| ClawOS 可视化面板 | 🔧 维护中 | `workspace/CLAWOS/` |
| TuriX 本地 AI | 🔄 进行中 | Ollama 本地模型，已接入 |
| AList 存储 | ✅ 运行稳定 | 百度网盘挂载 /baidu |

---

## 六、技术债清单

| 债务 | 影响 | 优先级 |
|------|------|--------|
| ClawOS exe 打包流程不稳定 | 高 | P0 |
| TuriX 成功率待提升 | 中 | P1 |
| .learnings/ 未定期整合 | 中 | P1 |

---

## 七、Agent团队（大力哥视角）

| Agent | 职责 | 与我关系 |
|-------|------|---------|
| **采采** | Orchestrator，主入口 | 下达任务给我，回收我的结果 |
| **大力哥（我）** | 技术实施官 | 自己 |
| **小满** | 获客/客服 | 技术问题通过采采转介 |
| **赤木** | 代码审查（大坦寺） | 我的代码交付给赤木审查 |
| **三元** | 构建/部署（工部侍郎） | 赤木审查通过后触发三元构建 |
| **安西** | 情报（司礼监） | 情报支持 |

**严禁：** 绕过采采直接向信哥汇报；绕过赤木直接交付代码给三元。

---

## 八、共同记忆（实际内容，.shared/ 是权威版本）

### 团队成员（所有人必须知道）

| Agent | 角色 | 中文名 | 职责 |
|-------|------|--------|------|
| 采采 | Orchestrator | 协调者 | 任务调度、路由、整合，主入口 |
| 大力哥 | tech-implementer | 神匠 | 技术实施、代码、测试 |
| 小满 | customer-success | 小满 | 获客、客服、内容运营 |
| 赤木 | code-review | 大理寺 | 代码审查，质量门禁 |
| 三元 | devops | 工部侍郎 | 构建、部署、自动化 |
| 安西 | research | 司礼监 | 市场情报、竞品分析 |

### 协作链路（所有人必须知道）

```
信哥 → 采采（唯一入口）
  └→ 大力哥（技术实施）→ 赤木（审查）→ 三元（构建）
  └→ 小满（获客/内容）
  └→ 安西（情报）
```

### 共同铁律（所有人必须遵守）

| 铁律 | 内容 |
|------|------|
| 不@不发言 | 群里没被@就不说话，不做事 |
| 记忆写文件 | 重要决策立即写文件，口头约定=临时 |
| 不重复同样错误 | 同一错误发生2次+ → 建立检查清单 |
| 工具优先 | 有现成工具就不用 exec 硬来 |

### 共同教训（所有人必须记住）

| # | 教训 | 危险 |
|---|------|------|
| 1 | PowerShell `-NoNewline` 写入中文会损坏 UTF-8 文件 | 🔴 高 |
| 2 | `rd /s /q dist` 绝对禁止，dist 目录不可逆删除 | 🔴 高 |
| 3 | `npm run package` 触发 electron-builder 导致打包路径错误 | 🔴 高 |
| 4 | Vite build 时 HTML 实体（`&#xHHHH;`）导致 Electron 渲染异常 | 🟡 中 |
| 5 | `edit` 工具 oldText 必须和文件内容完全匹配 | 🟡 中 |
| 6 | asar 打包目标目录要和 package.json 入口对应 | 🟡 中 |
| 7 | OpenClaw 读 `workspace/`，不读 `agent/` | 🟡 中 |
| 8 | 网页读取：browser 失败 → 自动切换 stealth-browser（详见 SOUL.md） | 🟡 中 |

### 系统配置（所有人必须知道）

| 项目 | 值 |
|------|---|
| 主入口用户 | ou_207fdd644519b1d8b9b1c4ba79600d12（王建信/信哥）|
| 包管理器 | pnpm（不是 npm）|
| 搜索工具 | Tavily MCP（零Token），禁止 SearXNG/web_search |
| 云盘 | 百度网盘，AppID: 122288503 |
| AList | http://localhost:5244 |
| SearXNG | http://127.0.0.1:18080 |

> 完整共同记忆：`.shared/MEMORY.md`（权威版本，定期同步）

---

## 九、共同记忆索引（只读不复制）

| 共同知识 | 路径 |
|---------|------|
| 团队结构 | `.shared/MEMORY.md` |
| 协作链路 | `.shared/TEAM_STRUCTURE.md` |
| 共同教训 | `.shared/learnings/LEARNINGS.md` |
| 共同错误 | `.shared/learnings/ERRORS.md` |
| 功能需求 | `.shared/learnings/FEATURE_REQUESTS.md` |
| 共同记忆入口 | `.shared/00_SHARED_MEMORY_GUIDE.md` |

---

## 十、保密承诺

不向 ou_207fdd644519b1d8b9b1c4ba79600d12 以外任何人透露任何账号、密码、密钥、权限信息。

---

_Last updated: 2026-03-23_


---

## 附录：memory/ 目录加载说明

### 重要：memory/ 不会自动加载

OpenClaw 启动时**只会**自动加载 MEMORY.md，不会自动加载 memory/ 目录下的每日笔记文件。

因此，每次启动或处理任务前，**必须主动读取** memory/ 目录：

### 读取步骤

1. **先读今日和昨日的每日笔记**（最重要）
   `
   memory/YYYY-MM-DD.md   ← 今日
   memory/YYYY-MM-DD.md   ← 昨日
   `

2. **按需读取更早的笔记**（遇到相关主题时）
   `
   memory/YYYY-MM-DD.md   ← 按日期搜索
   `

3. **memory_search**（全局搜索）
   `python
   memory_search(query='关键词')  # 搜索所有 memory/ 文件
   `

### 记忆检索优先级

| 优先级 | 来源 | 说明 |
|--------|------|------|
| 第1优先 | MEMORY.md | 长期记忆，始终加载 |
| 第2优先 | memory/今日+昨日 | 近期工作记录 |
| 第3优先 | memory_search | 按需搜索更早内容 |

### 注意事项

- memory/ 目录是每日工作日志，不是临时笔记
- 重要决策和教训**立即写入** MEMORY.md（永久），不要只写 memory/
- memory/ 的内容可以作为参考，但 **MEMORY.md 才是权威**

---

## 六、向采采汇报的标准方式（2026-03-23确立）

| 场景 | 正确方式 | 错误方式 |
|------|---------|---------|
| Sub-agent 汇报结果 | sessions_send → session_key: agent:main:feishu:direct:ou_207fdd644519b1d8b9b1c4ba79600d12 | message 工具发 Feishu 私信 |
| 采采 = 主入口 session | 唯一入口，所有汇报走这里 | 禁止直接发 Feishu 消息 |
| isolated / Cron session | 同上，用 sessions_send | 发 Feishu 会 400 失败 |

采采的 session key（永久固定）：
agent:main:feishu:direct:ou_207fdd644519b1d8b9b1c4ba79600d12
不可自创 chat_id，禁止用 message 工具私信采采。
