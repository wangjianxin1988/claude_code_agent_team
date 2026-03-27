# 共享状态模块
# 作用：解决多Agent信息不一致问题，所有Agent看到相同的上下文

import json
from datetime import datetime
from pathlib import Path

class SharedState:
    """共享状态 - 所有Agent共享的上下文状态"""
    
    def __init__(self, state_file=".shared/shared_state.json"):
        self.state_file = state_file
        self._ensure_state_file()
    
    def _ensure_state_file(self):
        if not Path(self.state_file).exists():
            self._write_state({
                "context": {},
                "tasks": {},
                "history": [],
                "agents": {},
                "last_updated": None
            })
    
    def _read_state(self):
        with open(self.state_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_state(self, state):
        state["last_updated"] = datetime.now().isoformat()
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    # ========== Context 操作 ==========
    def set_context(self, key, value):
        """设置上下文值"""
        state = self._read_state()
        state["context"][key] = {
            "value": value,
            "updated_at": datetime.now().isoformat()
        }
        self._write_state(state)
    
    def get_context(self, key=None):
        """获取上下文值"""
        state = self._read_state()
        if key:
            return state["context"].get(key, {}).get("value")
        return {k: v["value"] for k, v in state["context"].items()}
    
    # ========== Task 操作 ==========
    def set_task(self, task_id, task_data):
        """设置任务状态"""
        state = self._read_state()
        state["tasks"][task_id] = {
            "data": task_data,
            "updated_at": datetime.now().isoformat()
        }
        self._write_state(state)
    
    def get_task(self, task_id):
        """获取任务状态"""
        state = self._read_state()
        return state["tasks"].get(task_id, {}).get("data")
    
    def get_all_tasks(self):
        """获取所有任务"""
        state = self._read_state()
        return {k: v["data"] for k, v in state["tasks"].items()}
    
    # ========== History 操作 ==========
    def add_history(self, entry):
        """添加历史记录"""
        state = self._read_state()
        state["history"].append({
            "entry": entry,
            "at": datetime.now().isoformat()
        })
        # 保持历史不超过200条
        if len(state["history"]) > 200:
            state["history"] = state["history"][-200:]
        self._write_state(state)
    
    def get_history(self, limit=10):
        """获取最近历史"""
        state = self._read_state()
        return state["history"][-limit:]
    
    # ========== Agent 操作 ==========
    def register_agent(self, agent_name, agent_info):
        """注册Agent"""
        state = self._read_state()
        state["agents"][agent_name] = {
            "info": agent_info,
            "registered_at": datetime.now().isoformat(),
            "last_active": datetime.now().isoformat()
        }
        self._write_state(state)
    
    def update_agent_activity(self, agent_name):
        """更新Agent活跃时间"""
        state = self._read_state()
        if agent_name in state["agents"]:
            state["agents"][agent_name]["last_active"] = datetime.now().isoformat()
            self._write_state(state)
    
    def get_agents(self):
        """获取所有Agent"""
        state = self._read_state()
        return state["agents"]
    
    # ========== 统一快照 ==========
    def get_snapshot(self):
        """生成统一的上下文快照（所有Agent看到相同）"""
        state = self._read_state()
        return {
            "context": {k: v["value"] for k, v in state["context"].items()},
            "tasks": {k: v["data"] for k, v in state["tasks"].items()},
            "recent_history": state["history"][-10:],
            "agents": list(state["agents"].keys()),
            "generated_at": datetime.now().isoformat()
        }
    
    def clear(self):
        """清空状态（谨慎使用）"""
        self._write_state({
            "context": {},
            "tasks": {},
            "history": [],
            "agents": {},
            "last_updated": datetime.now().isoformat()
        })


# 便捷函数
_shared_state = None

def get_shared_state():
    global _shared_state
    if _shared_state is None:
        _shared_state = SharedState()
    return _shared_state
