# 任务封装模块
# 作用：标准化任务格式，确保信息传递不丢失

import json
import uuid
from datetime import datetime
from pathlib import Path

class TaskEnvelope:
    """任务封装 - 标准化任务格式，确保上下文完整传递"""
    
    def __init__(self, state_file=".shared/task_envelope_state.json"):
        self.state_file = state_file
        self._ensure_state_file()
    
    def _ensure_state_file(self):
        if not Path(self.state_file).exists():
            self._write_state({"envelopes": {}})
    
    def _read_state(self):
        with open(self.state_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_state(self, state):
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def create(self, original_user, original_message, context=None):
        """创建任务封装"""
        task_id = str(uuid.uuid4())[:8]
        envelope = {
            "task_id": task_id,
            "original_user": original_user,
            "original_message": original_message,
            "context": context or {
                "history": [],
                "attachments": [],
                "priority": "normal",
                "deadline": None
            },
            "trace": [{
                "from": "coordinator",
                "to": None,
                "at": datetime.now().isoformat(),
                "action": "created"
            }],
            "created_at": datetime.now().isoformat()
        }
        
        state = self._read_state()
        state["envelopes"][task_id] = envelope
        self._write_state(state)
        
        return envelope
    
    def add_trace(self, task_id, from_agent, to_agent, action):
        """添加传递轨迹"""
        state = self._read_state()
        if task_id in state["envelopes"]:
            state["envelopes"][task_id]["trace"].append({
                "from": from_agent,
                "to": to_agent,
                "at": datetime.now().isoformat(),
                "action": action
            })
            self._write_state(state)
        return state["envelopes"].get(task_id)
    
    def get(self, task_id):
        """获取任务封装"""
        state = self._read_state()
        return state["envelopes"].get(task_id)
    
    def get_context(self, task_id):
        """获取标准化上下文"""
        envelope = self.get(task_id)
        if envelope:
            return envelope.get("context", {})
        return {}
    
    def format_for_agent(self, task_id, agent_name):
        """格式化为Agent可读的任务描述"""
        envelope = self.get(task_id)
        if not envelope:
            return None
        
        # 添加传递轨迹
        self.add_trace(task_id, envelope.get("last_agent"), agent_name, "dispatched")
        
        return {
            "task_id": task_id,
            "user": envelope["original_user"],
            "original_request": envelope["original_message"],
            "context": envelope["context"],
            "trace": envelope["trace"],
            "instructions": f"请完成以下任务，完成后返回结果给我（不要直接回复用户）：{envelope['original_message']}"
        }


# 便捷函数
_task_envelope = None

def get_task_envelope():
    global _task_envelope
    if _task_envelope is None:
        _task_envelope = TaskEnvelope()
    return _task_envelope
