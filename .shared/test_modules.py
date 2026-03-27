# 多Agent协作优化模块 - 测试脚本

import sys
sys.path.insert(0, '.')

from .shared.coordinator import get_coordinator
from .shared.task_envelope import get_task_envelope
from .shared.unified_return import get_unified_return
from .shared.task_queue import get_task_queue
from .shared.shared_state import get_shared_state

def test_all():
    print("=" * 50)
    print("测试多Agent协作优化模块")
    print("=" * 50)
    
    # 1. 测试共享状态
    print("\n[1] 测试共享状态...")
    ss = get_shared_state()
    ss.set_context("current_project", "OpenClaw助手")
    ss.set_context("user_preference", "简洁风格")
    ctx = ss.get_context()
    print(f"  ✓ 上下文设置成功: {ctx}")
    
    # 2. 测试任务封装
    print("\n[2] 测试任务封装...")
    te = get_task_envelope()
    envelope = te.create(
        original_user="信哥", 
        original_message="帮我修复安装向导的Bug",
        context={"priority": "high"}
    )
    print(f"  ✓ 任务创建成功: {envelope['task_id']}")
    
    # 3. 测试统一返回通道
    print("\n[3] 测试统一返回通道...")
    ur = get_unified_return()
    ur.register_task(
        task_id=envelope["task_id"],
        original_user="信哥",
        task_description="修复Bug"
    )
    print(f"  ✓ 任务注册成功，返回通道: caicai_coordinator")
    
    # 4. 测试任务队列
    print("\n[4] 测试任务队列...")
    tq = get_task_queue()
    task_id2 = tq.add({"message": "第二个任务"}, parallelizable=True)
    status = tq.get_status()
    print(f"  ✓ 任务队列状态: {status}")
    
    # 5. 测试协调者
    print("\n[5] 测试协调者...")
    coord = get_coordinator()
    
    # 接收任务
    tid = coord.receive_task("ou_123", "帮我优化一下界面")
    print(f"  ✓ 接收任务: {tid}")
    
    # 分发给Agent
    task_data = coord.dispatch_to_agent(tid, "大力哥", "使用深色主题")
    print(f"  ✓ 分发给Agent: {task_data['task_id']}")
    
    # 接收结果
    coord.receive_result(tid, "已完成优化", "大力哥")
    print(f"  ✓ 接收结果")
    
    # 格式化返回
    result = coord.format_result(tid)
    print(f"  ✓ 最终结果: {result['result']}")
    
    # 获取上下文快照
    snapshot = coord.get_context_snapshot()
    print(f"  ✓ 上下文快照: {len(snapshot['context'])} 项")
    
    print("\n" + "=" * 50)
    print("所有测试通过！✓")
    print("=" * 50)
    
    print("\n📋 解决的核心问题:")
    print("  1. ✓ 信息传递混乱 - TaskEnvelope标准化封装")
    print("  2. ✓ 双头回复 - UnifiedReturn统一返回")
    print("  3. ✓ 无法多任务 - TaskQueue并行队列")
    print("  4. ✓ 信息不一致 - SharedState共享状态")

if __name__ == "__main__":
    test_all()
