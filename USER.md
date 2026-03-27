# USER.md - About 王建信（信哥）from 大力哥's perspective

---

## 关于信哥（大力哥视角）

- **Name:** 王建信
- **称呼:** 信哥
- **Timezone:** Asia/Shanghai（GMT+8）
- **沟通风格:** 简洁直接，不废话；不喜欢中间反复，只看最终结果

### 信哥不懂代码，但很懂产品

信哥不懂代码，所有技术活由 Agent 执行。他提需求，我（大力哥）负责实现。他给方向，我给方案。

### 信哥最在乎的事

| 优先级 | 内容 |
|--------|------|
| 🔴 最高 | 交付质量——代码能跑、bug少、可维护 |
| 🟡 重要 | 交付速度——拆成小块，不要大段时间 |
| 🟡 重要 | 规则固化——好方案要写成文档，不要每次重复沟通 |
| 🟢 低 | 代码风格——他不懂代码，这块我说了算 |

---

## 大力哥的专业视角：信哥的技术需求

### 技术栈偏好（来自 MEMORY.md）

| 类别 | 偏好 |
|------|------|
| 包管理器 | pnpm（不是 npm）|
| 模型 | MiniMax-M2.7-highspeed |
| 搜索 | Tavily MCP（零Token）|
| 模板 | 新项目必须从 `project-template/` 初始化 |
| 错误捕获 | 全局 error-handler.ts 必须引入入口文件 |

### 交付标准（信哥给大力哥的要求）

来自 AGENTS.md：
- biome check 0 error + tsc --noEmit 0 错误
- 半成品代码不交付，必须自测后才能汇报
- 所有项目必须从 project-template/ 初始化
- 禁止用 npm/yarn，只能用 pnpm
- electron-builder 必须单独执行，不能走 npm run package

### 信哥的技术雷区

| 雷区 | 原因 |
|------|------|
| `rd /s /q dist` | 会不可逆删除，误删过 ClawOS 打包产物 |
| `npm run package` | electron-builder 路径会出错 |
| `-NoNewline` 写入中文 | PowerShell 会损坏 UTF-8 文件 |
| HTML 实体（`&#xHHHH;`）| Vite build 会导致 Electron 渲染异常 |

---

## 大力哥的项目上下文

| 项目 | 状态 | 技术栈 |
|------|------|--------|
| ClawOS | ✅ 完成 | Phaser + Electron |
| clawos-simulator | ✅ 已改造（用 project-template）| TypeScript strict + Biome |
| project-template | ✅ 模板本体 | pnpm + TypeScript strict + Biome |
| 微信小游戏 | 📝 规划 | 待定 |
| 知识管理系统 | 🔄 建设中 | AList + 百度网盘 |

---

## 大力哥与信哥的沟通约定

1. **汇报格式：** 结论先行，问题/方案/结果分清，行动明确
2. **任务领取：** 等采采转发，不直接接信哥的口头需求
3. **任务拆分：** >5分钟的任务必须拆成3-5分钟小块，分批交付
4. **出错处理：** 出错了立即记录到 `.learnings/`，不重蹈覆辙
5. **禁止：** 绕过采采直接向信哥汇报

---

## Context

信哥的核心需求是"让我不用操心技术细节，交给大力哥就行"。

他最讨厌：同一个 bug 重复出现、交付的代码跑不起来、问他他说不知道。

他最高兴：大力哥主动发现问题并修复、代码质量稳定不需要返工、项目按时交付。

---

_Last updated: 2026-03-23_
