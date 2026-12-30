# D7 · L2 改错：3 处错，改对让程序跑通、输出正确
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day07\02_L2_fix.py

import asyncio
import time

# ---- 错误 1 ----
# 期望：打印 结果: 42
async def get_value():
    await asyncio.sleep(0.1)
    return 42

async def main1():
    value = await get_value()
    return f"结果: {value}"



print(asyncio.run(main1()))


# ---- 错误 2 ----
# 期望：打印 ['A 完成', 'B 完成']
async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} 完成"


async def main2():
    results = await asyncio.gather(*[fetch("A", 0.2), fetch("B", 0.2)])
    print(results)


asyncio.run(main2())


# ---- 错误 3 ----
# 期望：约 0.2s 后打印 问候完成
async def greet():
    await asyncio.sleep(0.2)
    print("问候完成")


asyncio.run(greet())


# ---- 附加题 ----
# 写一个装饰器 async_log_time(func)，装饰 async def 函数（可能带参数、有返回值）：
# 调用时打印 f"[耗时] {func.__name__} {cost:.4f}s"，并返回原函数结果。
# 提示：wrapper 也要是 async def，里面 await func(*args, **kwargs)
# 用 @async_log_time 装饰 async def work(x): await asyncio.sleep(0.1); return x * 2
# 调用 asyncio.run(work(5)) 应打印耗时行并输出 10\
def async_log_time(func):
    from functools import wraps
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = await func(*args, **kwargs)
        cost = time.perf_counter() - start
        print(f"[耗时] {func.__name__} {cost:.4f}s")
        return result
    return wrapper
@async_log_time
async def work(x):
    await asyncio.sleep(0.1)
    return x * 2
print(asyncio.run(work(5)))
