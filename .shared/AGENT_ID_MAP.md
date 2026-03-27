# AGENT_ID_MAP.md - Agent 短ID与SessionKey映射表
# 定位: 共同知识层（L1），团队共享
# 最后更新: 2026-03-26

---

## 一、映射表

| Agent | 中文名 | 飞书 open_id | Session Key (sessions_send 用) | 飞书 App ID |
|-------|--------|-------------|-------------------------------|-------------|
| main | 采采 | ou_207fdd644519b1d8b9b1c4ba79600d12 | agent:main:feishu:direct:ou_207fdd644519b1d8b9b1c4ba79600d12 | cli_a928e175bd799cb5 |
| tech-implementer | 大力哥 | ou_43ab5774dd752ae1a57f9fb7f1ef8860 | agent:tech-implementer:feishu:direct:ou_43ab5774dd752ae1a57f9fb7f1ef8860 | cli_a93be00ece395cc2 |
| customer-success | 小满 | ou_55266b1b6f04c35683178e1fcd5cd495 | agent:customer-success:feishu:direct:ou_55266b1b6f04c35683178e1fcd5cd495 | cli_a93dc2826fb8dcd4 |
| code-review | 赤木 | ou_705429a0d454c1b94e0907d4bf4beb0c | agent:code-review:feishu:direct:ou_705429a0d454c1b94e0907d4bf4beb0c | cli_a935629170b89bd9 |
| devops | 三元 | ou_cb3d0f1dd355f37d644dee395b6e109f | agent:devops:feishu:direct:ou_cb3d0f1dd355f37d644dee395b6e109f | cli_a93562cf72385bc2 |
| research | 安西 | ou_9e3c60c21bb5d8fe6a5eef7a9deaf6e4 | agent:research:feishu:direct:ou_9e3c60c21bb5d8fe6a5eef7a9deaf6e4 | cli_a935632791385bd2 |

---

## 二、用法

### sessions_send 示例

sessions_send(
  sessionKey: 'agent:tech-implementer:feishu:direct:ou_43ab5774dd752ae1a57f9fb7f1ef8860',
  message: '任务内容...'
)

### 短ID引用规则

- 所有 Agent 间通信统一使用 Session Key
- Session Key 是唯一真实来源
- 禁止硬编码 open_id，优先使用短ID（采采/大力哥/小满/赤木/三元/安西）

---

## 三、数据来源

- 采集时间: 2026-03-26 00:20 GMT+8
- 来源: sessions_list API 实时查询
- 验证状态: ✅ 已验证

---

_Last updated: 2026-03-26_
