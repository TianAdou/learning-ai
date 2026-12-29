# D6 · 业务变形：给工单处理函数加装饰器（日志 / 计时 / 重试）
# 数据：day02/tickets.json（7 条，T007 缺 status）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day06\04_business.py
#
# 背景：handle_ticket 要调外部系统（这里用计数模拟网络抖动）。线上需要：
#   - 记录每次调用（log_call）
#   - 统计耗时（timer）
#   - 失败自动重试（retry）
# 用装饰器实现，handle_ticket 本身一行不改 —— 这就是装饰器的价值。
#
# 任务：
# 1) log_call(func)：调用时打印 "[LOG] 调用 函数名(参数)"
# 2) timer(func)：调用后打印 "[TIME] 函数名 0.0000s"（4 位小数）
# 3) retry(times=3)：带参数装饰器。func 抛异常时重试最多 times 次，
#    每次失败打印 "[RETRY] 第 n 次失败: 错误信息，重试..."；成功返回结果；
#    全部失败把最后一次异常抛出
# 4) handle_ticket(ticket_id: str) -> str：
#    - 从 day02/tickets.json 找 ticket_id，找不到 raise ValueError(f"工单不存在: {ticket_id}")
#    - 模拟不稳定：同一 ticket_id 前 2 次调用 raise ConnectionError("模拟网络抖动")，第 3 次成功
#    - 成功返回 f"{ticket_id} -> {channel} ({status})"，缺 status 填 "unknown"
# 5) main：用 @log_call @timer @retry(3) 依次装饰 handle_ticket，
#    调 handle_ticket("T001")、handle_ticket("T005")、handle_ticket("T999")
#    T999 最终 ValueError 由 main 捕获，打印 f"处理失败: {e}"，程序不崩
#
# 验收：
# 1) T001、T005：每次调用有 1 条 [LOG] + 2 条 [RETRY] + 1 条 [TIME]，最后打印结果
# 2) T999：打印 [LOG]，重试 3 次后打印 "处理失败: 工单不存在: T999"
# 3) handle_ticket 函数体里没有 print / try / 重试代码（全在装饰器里）
# 4) 日志里能看到函数名和参数（T001 时显示 ('T001',)）

import json
import os
import time
from functools import wraps

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE_DIR, "day02", "tickets.json")


def log_call(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"[LOG] 调用 {func.__name__}{args}")
        return func(*args,**kwargs)
    return wrapper

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end =time.perf_counter()
        print(f"[TIME] {func.__name__} {end - start:.4f}s")
        return result
    return wrapper


def retry(times=3):
    def decoration(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            last_error =None
            for _ in range(times):
                try:
                    return func(*args,**kwargs)
                except Exception as e:
                    last_error=e
                    print(f"[RETRY] 第 {_+1} 次失败: {e}，重试...")
            raise last_error
        return wrapper
    return decoration




_attempts:dict[str,int]={}
def main() -> None:
    @log_call
    @timer
    @retry(3)
    def handle_ticket(ticket_id: str) -> str:
        with open(DATA, "r", encoding="utf-8") as f:
            tickets = json.load(f)
        target =None
        for ticket in tickets:
            if ticket['ticket_id'] == ticket_id:
                target = ticket
                break
        if target is None:
            raise ValueError(f"工单不存在:{ticket_id}")
        _attempts[ticket_id] = _attempts.get(ticket_id, 0) + 1
        if _attempts[ticket_id] <= 2:
            raise ConnectionError("模拟网络抖动")
        channel = target['channel']
        status = target.get('status',"unknown")
        return f"{ticket_id} -> {channel} ({status})"

    print(handle_ticket("T001"))
    print(handle_ticket("T005"))
    try:
        print(handle_ticket("T999"))
    except Exception as e:
        print(f"处理失败: {e}")


if __name__ == "__main__":
    main()
