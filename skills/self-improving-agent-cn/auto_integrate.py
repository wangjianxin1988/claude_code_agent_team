# Self-Improving Agent 自动集成
# 自动调用skill工具记录错误和纠正

import subprocess
import os
import re
from datetime import datetime

# 技能脚本路径
SKILL_DIR = os.path.expanduser("~/.openclaw/workspace/.agents/skills/self-improving-agent-cn")
MEMORY_DIR = os.path.expanduser("~/.openclaw/workspace/self-improving")

def log_error(command, error_msg, fix=None, priority="high"):
    """记录错误到skill记忆系统"""
    # 直接写入markdown文件
    errors_file = f"{MEMORY_DIR}/errors.md"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    entry = f"""
### {timestamp} — Priority: {priority}
- **Command:** {command}
- **Error:** {error_msg}
- **Fix:** {fix or '待解决'}
"""
    
    with open(errors_file, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    
    print(f"[Self-Improving] 错误已记录: {command[:40]}...")

def log_correction(topic, wrong, correct, context=None):
    """记录用户纠正"""
    corrections_file = f"{MEMORY_DIR}/corrections.md"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    entry = f"""
### {timestamp}
- **Topic:** {topic}
- **Wrong:** {wrong}
- **Correct:** {correct}
- **Context:** {context or 'N/A'}
"""
    
    with open(corrections_file, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    
    print(f"[Self-Improving] 纠正已记录: {topic}")

def log_best_practice(category, practice, reason):
    """记录最佳实践"""
    practices_file = f"{MEMORY_DIR}/best_practices.md"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    entry = f"""
### {timestamp} — {category}
- **Practice:** {practice}
- **Reason:** {reason}
"""
    
    with open(practices_file, "a", encoding="utf-8") as f:
        f.write(entry + "\n")
    
    print(f"[Self-Improving] 最佳实践已记录: {category}")

def check_memory(keyword):
    """查询记忆"""
    keyword = keyword.lower()
    results = []
    
    # 检查错误记录
    errors_file = f"{MEMORY_DIR}/errors.md"
    if os.path.exists(errors_file):
        with open(errors_file, "r", encoding="utf-8") as f:
            content = f.read()
            if keyword in content.lower():
                results.append(("错误", content))
    
    # 检查纠正记录
    corrections_file = f"{MEMORY_DIR}/corrections.md"
    if os.path.exists(corrections_file):
        with open(corrections_file, "r", encoding="utf-8") as f:
            content = f.read()
            if keyword in content.lower():
                results.append(("纠正", content))
    
    return results
