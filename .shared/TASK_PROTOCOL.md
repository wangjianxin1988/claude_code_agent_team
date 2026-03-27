# TASK_PROTOCOL.md - 任务委派协议
# 定位: 共同知识层（L1），团队共享
# 最后更新: 2026-03-26

---

## 一、任务委派格式 (.shared/tasks/task_{id}.json)

```json
{
  "id": "task_{uuid}",
  "title": "任务标题",
  "description": "详细描述（可含多行）",
  "from": "委派方Agent名",
  "to": "执行方Agent名",
  "priority": "L1|L2|L3",
  "status": "pending|in_progress|done|blocked|failed",
  "created_at": "2026-03-26T00:37:00+08:00",
  "updated_at": "2026-03-26T00:37:00+08:00",
  "deadline": "2026-03-26T12:00:00+08:00",
  "done_criteria": [
    "标准1",
    "标准2"
  ],
  "context": {
    "project": "项目名",
    "notes": "其他备注"
  }
}
```

### 状态流转

```
pending → in_progress → done
                   ↘ blocked → in_progress（解除阻塞后）
                   ↘ failed（无法恢复，需重新委派）
```

---

## 二、结果回报格式 (.shared/results/task_{id}.json)

```json
{
  "task_id": "task_{uuid}",
  "status": "done|failed|blocked",
  "completed_at": "2026-03-26T01:00:00+08:00",
  "summary": "一句话结果概述",
  "evidence": [
    "证据1：文件路径或命令输出",
    "证据2"
  ],
  "output": {
    "type": "file|message|command",
    "path": "文件路径或输出内容"
  },
  "next_steps": [
    "下一步建议1",
    "下一步建议2"
  ],
  "blocker": null
}
```

---

## 三、委派流程

### 标准流程

1. **创建任务文件**
   - 生成 `task_{uuid}.json`，写入 `.shared/tasks/`
   - 初始状态: `status=pending`

2. **发送 HANDOFF**
   - 通过 `sessions_send` 发送任务详情
   - 包含: task_id、done_criteria、deadline

3. **等待唤醒**
   - 发完 HANDOFF 后，进入等待状态
   - 不主动轮询，等对方回报

4. **接收结果**
   - 读取 `.shared/results/task_{id}.json`
   - 验证 evidence 是否满足 done_criteria

5. **确认完成**
   - 满足标准: 更新 task status=done
   - 不满足: 发回重做（rejected）

---

## 四、任务ID生成规则

- 格式: `task_{yyyyMMdd}_{序列号}`
- 示例: `task_20260326_001`
- 序列号从001开始，每日独立递增

---

## 五、快捷命令

```bash
# 查看待处理任务
Get-ChildItem .shared\tasks\ -Filter "*.json" | Where-Object { (Get-Content $_.FullName -Raw | ConvertFrom-Json).status -eq "pending" }

# 查看已完成任务
Get-ChildItem .shared\results\ -Filter "*.json"
```

---

_Last updated: 2026-03-26_
