# 统一返回通道模块
# 作用：强制所有Agent通过协调者返回结果，避免双头回复

import json
import asyncio
from datetime import datetime
from pathlib import Path

class UnifiedReturn:
    """统一返回通道 - 只有协调者(采采)能回复用户"""
    
    def __init__(self, state_file=".shared/unified_return_state.json"):
        self.state_file = state_file
        self._ensure_state_file()
    
    def _ensure_state_file(self):
        """确保状态文件存在"""
        if not Path(self.state_file).exists():
            self._write_state({"active_tasks": {}, "return_queue": []})
    
    def _read_state(self):
        """读取状态"""
        with open(self.state_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_state(self, state):
        """写入状态"""
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def register_task(self, task_id, original_user, task_description):
        """注册任务，标记返回通道为协调者"""
        state = self._read_state()
        state["active_tasks"][task_id] = {
            "original_user": original_user,
            "task_description": task_description,
            "created_at": datetime.now().isoformat(),
            "status": "dispatched",
            "return_to": "caicai_coordinator"  # 强制返回给协调者
        }
        self._write_state(state)
        return state["active_tasks"][task_id]
    
    def mark_completed(self, task_id, result, agent_name):
        """标记任务完成，返回结果给协调者"""
        state = self._read_state()
        if task_id in state["active_tasks"]:
            state["active_tasks"][task_id]["status"] = "completed"
            state["active_tasks"][task_id]["result"] = result
            state["active_tasks"][task_id]["completed_by"] = agent_name
            state["active_tasks"][task_id]["completed_at"] = datetime.now().isoformat()
            
            # 加入返回队列
            state["return_queue"].append({
                "task_id": task_id,
                "original_user": state["active_tasks"][task_id]["original_user"],
                "result": result,
                "completed_by": agent_name
            })
            self._write_state(state)
        return state["active_tasks"].get(task_id)
    
    def get_pending_results(self):
        """获取待返回的结果"""
        state = self._read_state()
        return state.get("return_queue", [])
    
    def pop_result(self, task_id):
        """取出结果后删除"""
        state = self._read_state()
        queue = state.get("return_queue", [])
        result = None
        state["return_queue"] = [r for r in queue if r["task_id"] != task_id]
        self._write_state(state)
        return result
    
    def forbid_direct_reply(self, agent_name):
        """记录禁止直接回复的Agent"""
        state = self._read_state()
        if "forbidden_agents" not in state:
            state["forbidden_agents"] = []
        if agent_name not in state["forbidden_agents"]:
            state["forbidden_agents"].append(agent_name)
        self._write_state(state)


# 便捷函数
_unified_return = None

def get_unified_return():
    global _unified_return
    if _unified_return is None:
        _unified_return = UnifiedReturn()
    return _unified_return
