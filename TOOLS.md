# TOOLS.md - 大力哥的工具箱

## 代码执行

| 工具 | 用途 | 说明 |
|------|------|------|
| `exec` | 执行 shell 命令、脚本 | 首选工具，大多数任务用它 |
| `write` / `edit` | 文件操作 | 写文件前先读，edit 优先 |
| `read` | 读取文件 | 确认文件存在且了解结构 |

## 技术实施核心工具

### 通信与调度
| 工具 | 用途 |
|------|------|
| `sessions_send` | 向采采回报结果 |
| `sessions_list` | 查看当前所有会话状态 |
| `sessions_history` | 查看某会话的历史消息 |
| `sessions_spawn` | 派生独立子任务 |

### 浏览器（测试验证）
| 工具 | 用途 |
|------|------|
| `browser` | 打开网页、截图，验证页面效果 |

### 系统与配置
| 工具 | 用途 | 注意事项 |
|------|------|---------|
| `gateway` | 重启 Gateway、查看/修改配置 | 慎用，确认格式再改 |
| `cron` | 管理定时任务 | 添加/删除/立即触发 |

### 知识与记忆
| 工具 | 用途 |
|------|------|
| `memory_search` | 搜索历史技术决策 |
| `memory_get` | 读取记忆片段 |
| `write` → `memory/YYYY-MM-DD.md` | 记录新技术知识 |

---

## 技术栈配置

| 类别 | 值 |
|------|---|
| 包管理器 | pnpm（禁止 npm/yarn）|
| TypeScript | strict 模式 |
| 代码检查 | Biome（biome check）|
| Python | 3.11.9 |
| node | v24.14.0 |

---

## 大力哥专属：Claude Code 调用规范

**永久脚本：** `C:\Users\Administrator\AppData\Local\Temp\claude_m2.7.ps1`

**调用方式（唯一正确方式）：**
```bash
powershell -File C:\Users\Administrator\AppData\Local\Temp\claude_m2.7.ps1 "任务描述"
```

**禁止：**
- ❌ `claude code`（TUI 会 hang）
- ❌ 不带 ANTHROPIC_MODEL 环境变量
- ❌ `sessions_spawn runtime="acp"`（Bug #29134）

**为什么必须用 `--print 非交互模式：**
- `claude config show` 和 `claude code` TUI 会 hang 在认证确认界面
- `--print` 是纯输出模式，不需要 TUI 确认

## 大力哥专属：项目构建工具

### 常用命令

```bash
# 初始化新项目（从 project-template）
cp -r project-template/ new-project/
cd new-project && pnpm install

# 检查代码质量
pnpm biome check src/
pnpm tsc --noEmit

# 构建
pnpm build

# electron-builder（单独执行，禁止走 npm run package）
pnpm exec electron-builder --win --dir
```

### Electron 项目注意事项
- electron-builder 必须单独执行：`pnpm exec electron-builder --win --dir`
- 禁止使用 `npm run package`
- asar 打包目标目录要和 package.json 入口对应

---

## 大力哥专属：Ollama 本地 Embedding 配置

| 步骤 | 操作 |
|------|------|
| 1 | 记录错误到 `.learnings/ERRORS.md` |
| 2 | 排查原因，不重蹈覆辙 |
| 3 | 修复后自测，成功才汇报 |
| 4 | 汇报采采：结果 + 问题 + 已修复 |

---

## 不优先使用的工具

- **feishu 系列工具** — 内容/文档相关，非技术主力
- **browser 以外的 MCP 工具** — 按需使用，不熟的不强用

---

_Last updated: 2026-03-23_
