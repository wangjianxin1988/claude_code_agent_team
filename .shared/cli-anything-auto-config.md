# CLI-Anything 自动触发配置

**Agent**: 采采 / 大力哥 / 小满  
**创建日期**: 2026-03-16  
**用途**: 自动检测并构建 CLI 工具

---

## 自动触发规则

### 规则 1：新软件集成

**触发条件**:
- 用户提到"让 XX 支持命令行"
- 用户提到"给 XX 添加 CLI"
- 用户提到"自动化 XX 软件"
- 检测到未知的 GUI 软件需要集成

**动作**:
```
@cli-anything build a CLI for <software-path>
```

### 规则 2：功能扩展

**触发条件**:
- 用户说"XX 软件还需要支持 YY 功能"
- 用户说"给 XX 添加更多命令"

**动作**:
```
@cli-anything:refine <software-path> "添加 YY 功能支持"
```

### 规则 3：批量工具化

**触发条件**:
- 用户需要批量处理文件
- 用户需要自动化重复操作
- 用户提到"脚本化"

**动作**:
```
@cli-anything build a CLI for <software-path>
然后生成批量处理脚本
```

---

## 使用示例

### 手动使用

```bash
# 为 GIMP 构建 CLI
@cli-anything build a CLI for ./gimp

# 为 Blender 构建 CLI
@cli-anything build a CLI for ./blender

# 为自定义软件构建 CLI
@cli-anything build a CLI for /path/to/myapp

# 完善现有 CLI
@cli-anything:refine ./gimp "添加批量处理功能"
```

### 自动使用（推荐场景）

| 场景 | 自动触发 | 输出 |
|------|---------|------|
| 需要自动化 AList | 检测到 AList 安装 | AList CLI 工具 |
| 需要自动化 SearXNG | 检测到 SearXNG | SearXNG CLI 工具 |
| 需要批量处理图片 | 检测到 GIMP/Photoshop | 图片批处理 CLI |
| 需要自动化办公 | 检测到 LibreOffice | 文档处理 CLI |

---

## 实际应用建议

### 立即可以使用的场景

1. **自动化 AList 管理**
   ```
   @cli-anything build a CLI for C:\alist
   ```
   生成：alist-cli mount/list/sync 等命令

2. **自动化 SearXNG**
   ```
   @cli-anything build a CLI for http://localhost:8080
   ```
   生成：searxng search --query "xxx" --format json

3. **批量处理文档**
   ```
   @cli-anything build a CLI for LibreOffice
   ```
   生成：libreoffice convert --input *.docx --output pdf

---

## 注意事项

- 需要 Python 3.10+
- 目标软件需要安装
- 首次构建需要 5-10 分钟
- 可以多次 refine 完善功能

---

**启用状态**: 已配置，手动触发可用，自动触发待测试
