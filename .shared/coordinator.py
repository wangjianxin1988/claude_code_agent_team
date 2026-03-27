"""
Coordinator - Multi-Agent Task Coordination Module
"""

import json
import uuid
from datetime import datetime
from pathlib import Path


class Coordinator:
    """Coordinator - Unified multi-agent workflow management"""
    
    def __init__(self, state_dir=".shared"):
        self.state_dir = Path(state_dir)
        self._ensure_states()
    
    def _ensure_states(self):
        files = {
            "shared_state.json": {"context": {}, "tasks": {}, "history": [], "agents": {}},
            "unified_return_state.json": {"active_tasks": {}, "return_queue": []},
            "task_queue_state.json": {"pending": [], "running": [], "completed": [], "failed": []},
            "task_envelope_state.json": {"envelopes": {}}
        }
        for fname, default in files.items():
            path = self.state_dir / fname
            if not path.exists():
                with open(path, 'w', encoding='utf-8') as f:
                    json.dump(default, f, ensure_ascii=False)
    
    def _read_json(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_json(self, path, data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def receive_task(self, user_id, message, context=None):
        task_id = str(uuid.uuid4())[:8]
        now = datetime.now().isoformat()
        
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
        
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        returns["active_tasks"][task_id] = {
            "original_user": user_id,
            "task_description": message,
            "created_at": now,
            "status": "received",
            "return_to": "caicai_coordinator"
        }
        self._write_json(return_path, returns)
        
        queue_path = self.state_dir / "task_queue_state.json"
        queue = self._read_json(queue_path)
        queue["pending"].append({"task_id": task_id, "user": user_id, "message": message})
        self._write_json(queue_path, queue)
        
        shared_path = self.state_dir / "shared_state.json"
        shared = self._read_json(shared_path)
        shared["tasks"][task_id] = {"user": user_id, "message": message, "status": "received"}
        self._write_json(shared_path, shared)
        
        return task_id
    
    def dispatch_to_agent(self, task_id, agent_name, additional_instruction=None):
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        if task_id in returns["active_tasks"]:
            returns["active_tasks"][task_id]["status"] = "dispatched"
            returns["active_tasks"][task_id]["dispatched_to"] = agent_name
        self._write_json(return_path, returns)
        
        envelope_path = self.state_dir / "task_envelope_state.json"
        envelopes = self._read_json(envelope_path)
        envelope = envelopes["envelopes"].get(task_id, {})
        
        formatted = f"""[Task Forward] User: {envelope.get('original_message', '')}

Task ID: {task_id}
Agent: {agent_name}
{f'Additional: {additional_instruction}' if additional_instruction else ''}

Execute and return result to me, do not reply to user directly."""
        
        return {"task_id": task_id, "message": formatted, "agent": agent_name}
    
    def receive_result(self, task_id, result, agent_name):
        now = datetime.now().isoformat()
        
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        if task_id in returns["active_tasks"]:
            returns["active_tasks"][task_id]["status"] = "completed"
            returns["active_tasks"][task_id]["result"] = result
            returns["active_tasks"][task_id]["completed_by"] = agent_name
            returns["active_tasks"][task_id]["completed_at"] = now
            returns["return_queue"].append({"task_id": task_id, "result": result, "completed_by": agent_name})
        self._write_json(return_path, returns)
        
        queue_path = self.state_dir / "task_queue_state.json"
        queue = self._read_json(queue_path)
        queue["pending"] = [t for t in queue["pending"] if t["task_id"] != task_id]
        queue["completed"].append({"task_id": task_id, "completed_at": now})
        self._write_json(queue_path, queue)
        
        shared_path = self.state_dir / "shared_state.json"
        shared = self._read_json(shared_path)
        if task_id in shared["tasks"]:
            shared["tasks"][task_id]["status"] = "completed"
            shared["tasks"][task_id]["result"] = result
        shared["history"].append({"task_id": task_id, "agent": agent_name, "action": "completed", "at": now})
        self._write_json(shared_path, shared)
        
        return True
    
    def format_result(self, task_id):
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        task = returns["active_tasks"].get(task_id)
        
        if not task:
            return {"error": "Task not found"}
        
        envelope_path = self.state_dir / "task_envelope_state.json"
        envelopes = self._read_json(envelope_path)
        envelope = envelopes["envelopes"].get(task_id, {})
        
        return {
            "task_id": task_id,
            "original_request": envelope.get("original_message", ""),
            "result": task.get("result"),
            "completed_by": task.get("completed_by"),
            "completed_at": task.get("completed_at")
        }
    
    def get_pending_results(self):
        return_path = self.state_dir / "unified_return_state.json"
        returns = self._read_json(return_path)
        return returns.get("return_queue", [])


_coordinator = None

def get_coordinator():
    global _coordinator
    if _coordinator is None:
        _coordinator = Coordinator()
    return _coordinator
