# 任务队列模块
# 作用：支持多任务并行执行，解决串行等待问题

import json
import asyncio
import uuid
from datetime import datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

class TaskQueue:
    """任务队列 - 支持并行执行多个任务"""
    
    def __init__(self, state_file=".shared/task_queue_state.json", max_concurrent=3):
        self.state_file = state_file
        self.max_concurrent = max_concurrent
        self._ensure_state_file()
        self._running = False
    
    def _ensure_state_file(self):
        if not Path(self.state_file).exists():
            self._write_state({
                "pending": [],
                "running": [],
                "completed": [],
                "failed": []
            })
    
    def _read_state(self):
        with open(self.state_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _write_state(self, state):
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    
    def add(self, task_data, parallelizable=True):
        """添加任务到队列"""
        task_id = str(uuid.uuid4())[:8]
        task = {
            "task_id": task_id,
            "data": task_data,
            "parallelizable": parallelizable,
            "added_at": datetime.now().isoformat(),
            "status": "pending"
        }
        
        state = self._read_state()
        state["pending"].append(task)
        self._write_state(state)
        
        return task_id
    
    def get_next_serial(self):
        """获取下一个串行任务"""
        state = self._read_state()
        for task in state["pending"]:
            if not task.get("parallelizable", True):
                return task
        return state["pending"][0] if state["pending"] else None
    
    def get_parallel_batch(self, max_count=None):
        """获取一批可并行的任务"""
        max_count = max_count or self.max_concurrent
        state = self._read_state()
        batch = [t for t in state["pending"] if t.get("parallelizable", True)][:max_count]
        return batch
    
    def mark_running(self, task_ids):
        """标记任务为运行中"""
        state = self._read_state()
        
        # 从pending移到running
        state["pending"] = [t for t in state["pending"] if t["task_id"] not in task_ids]
        
        for tid in task_ids:
            for task in state.get("running", []):
                if task["task_id"] == tid:
                    task["status"] = "running"
                    task["started_at"] = datetime.now().isoformat()
        
        # 确保running列表存在
        if "running" not in state:
            state["running"] = []
        
        self._write_state(state)
    
    def mark_completed(self, task_id, result=None):
        """标记任务完成"""
        state = self._read_state()
        
        # 从running移到completed
        state["running"] = [t for t in state["running"] if t["task_id"] != task_id]
        
        task = {
            "task_id": task_id,
            "completed_at": datetime.now().isoformat(),
            "result": result,
            "status": "completed"
        }
        state["completed"].append(task)
        
        # 保持历史不超过100条
        if len(state["completed"]) > 100:
            state["completed"] = state["completed"][-100:]
        
        self._write_state(state)
    
    def mark_failed(self, task_id, error):
        """标记任务失败"""
        state = self._read_state()
        
        state["running"] = [t for t in state["running"] if t["task_id"] != task_id]
        
        task = {
            "task_id": task_id,
            "failed_at": datetime.now().isoformat(),
            "error": error,
            "status": "failed"
        }
        state["failed"].append(task)
        
        self._write_state(state)
    
    def get_status(self):
        """获取队列状态"""
        state = self._read_state()
        return {
            "pending": len(state["pending"]),
            "running": len(state["running"]),
            "completed": len(state["completed"]),
            "failed": len(state["failed"])
        }
    
    def get_task(self, task_id):
        """获取任务详情"""
        state = self._read_state()
        for lst in ["pending", "running", "completed", "failed"]:
            for task in state.get(lst, []):
                if task["task_id"] == task_id:
                    return task
        return None


# 便捷函数
_task_queue = None

def get_task_queue():
    global _task_queue
    if _task_queue is None:
        _task_queue = TaskQueue()
    return _task_queue
