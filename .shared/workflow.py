# 多Agent协作工作流 - 简化版
# 直接实现，不依赖其他模块

import json
import uuid
from datetime import datetime
from pathlib import Path


class Workflow:
    """
    多Agent协作工作流
    """
    
    def __init__(self):
        self.state_dir = Path(".shared")
        self._ensure_states()
    
    def _ensure_states(self):
        """确保状态文件存在"""
        # shared_state.json
        sf = self.state_dir / "shared_state.json"
        if not sf.exists():
            self._write_json(sf, {"context": {}, "tasks": {}, "history": [], "agents": {}})
        
        # unified_return_state.json
        uf = self.state_dir / "unified_return_state.json"
        if not uf.exists():
            self._write_json(uf, {"active_tasks": {}, "return_queue": []})
        
        # task_queue_state.json
        qf = self.state_dir / "task_queue_state.json"
        if not qf.exists():
            self._write_json(qf, {"pending": [], "running": [], "completed": [], "failed": []})
        
        # task_envelope_state.json
        ef = self.state_dir / "task_envelope_state.json"
        if not ef.exists():
            self._write_json(ef, {"envelopes": {}})
    
    def _read_json(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_json(self, path, data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def dispatch(self, user_id, message, agent, context=None, instruction=None):
        """分发任务"""
        task_id = str(uuid.uuid4())[:8]
        now = datetime.now().isoformat()
        
        # 1. 创建任务封装
        envelope_path = self.state_dir / "task_envelope_state.json"
        envelopes = self._read_json(envelope_path)
        envelopes["envelopes"][task_id] = {
            "task_id": task_id,
            "original_user": user_id,
            "original_message": message,
            "context": context or {},
            "created_at": now
        }
        self._write_json(envelope_path, envelopes)
        
        # 2. 注册统一返回
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        returns["active_tasks"][task_id] = {
            "original_user": user_id,
            "task_description": message,
            "created_at": now,
            "status": "dispatched",
            "return_to": "caicai_coordinator"
        }
        self._write_json(return_path, returns)
        
        # 3. 添加到队列
        queue_path = self.state_dir / "task_queue_state.json"
        queue = self._read_json(queue_path)
        queue["pending"].append({
            "task_id": task_id,
            "message": message,
            "agent": agent,
            "added_at": now,
            "status": "pending"
        })
        self._write_json(queue_path, queue)
        
        # 4. 更新共享状态
        shared_path = self.state_dir / "shared_state.json"
        shared = self._read_json(shared_path)
        shared["tasks"][task_id] = {
            "user": user_id,
            "message": message,
            "agent": agent,
            "status": "dispatched"
        }
        shared["history"].append({
            "action": "dispatch",
            "task_id": task_id,
            "agent": agent,
            "at": now
        })
        self._write_json(shared_path, shared)
        
        # 5. 格式化任务消息
        formatted = f"""【任务转发】用户@采采：{message}

需求分析：
- 用户需求：{message}

任务类型：
- Agent：{agent}

执行要求：
- 完成后返回结果给我，不要直接回复用户
{f"- 额外要求：{instruction}" if instruction else ""}

任务ID：{task_id}

请执行并回复结果。"""
        
        return {
            "task_id": task_id,
            "message": formatted,
            "agent": agent,
            "original_message": message
        }
    
    def complete(self, task_id, result, agent_name):
        """标记任务完成"""
        now = datetime.now().isoformat()
        
        # 1. 更新返回状态
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        if task_id in returns["active_tasks"]:
            returns["active_tasks"][task_id]["status"] = "completed"
            returns["active_tasks"][task_id]["result"] = result
            returns["active_tasks"][task_id]["completed_by"] = agent_name
            returns["active_tasks"][task_id]["completed_at"] = now
            returns["return_queue"].append({
                "task_id": task_id,
                "result": result,
                "completed_by": agent_name
            })
        self._write_json(return_path, returns)
        
        # 2. 更新队列
        queue_path = self.state_dir / "task_queue_state.json"
        queue = self._read_json(queue_path)
        queue["pending"] = [t for t in queue["pending"] if t["task_id"] != task_id]
        queue["completed"].append({
            "task_id": task_id,
            "result": result,
            "completed_at": now
        })
        self._write_json(queue_path, queue)
        
        # 3. 更新共享状态
        shared_path = self.state_dir / "shared_state.json"
        shared = self._read_json(shared_path)
        if task_id in shared["tasks"]:
            shared["tasks"][task_id]["status"] = "completed"
            shared["tasks"][task_id]["result"] = result
        shared["history"].append({
            "action": "complete",
            "task_id": task_id,
            "agent": agent_name,
            "result": str(result)[:50],
            "at": now
        })
        self._write_json(shared_path, shared)
    
    def format_reply(self, task_id):
        """格式化返回给用户的消息"""
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        task = returns["active_tasks"].get(task_id)
        
        if not task:
            return "❌ 任务未找到"
        
        envelope_path = self.state_dir / "task_envelope_state.json"
        envelopes = self._read_json(envelope_path)
        envelope = envelopes["envelopes"].get(task_id, {})
        
        reply = f"""【任务完成】

任务：{envelope.get('original_message', '未知')}

执行结果：
{task.get('result', '无结果')}

完成者：{task.get('completed_by', '未知')}
完成时间：{task.get('completed_at', '未知')}"""
        
        return reply
    
    def get_pending(self):
        """获取待返回的结果"""
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        return returns.get("return_queue", [])


# 全局单例
_workflow = None

def get_workflow():
    global _workflow
    if _workflow is None:
        _workflow = Workflow()
    return _workflow
