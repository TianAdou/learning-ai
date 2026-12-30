# D7 · L3 从零写（关掉 01_L1_copy.py 再写）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day07\03_L3_homework.py

import asyncio
import time

# 公共函数（题 1-3 都用）：复制理解即可，不用改
async def fetch(name, delay):
    await asyncio.sleep(delay)
    return f"{name} 完成"


# 题 1：串行 vs 并发
#   a. 写 async def run_serial()：依次 await fetch("A", 0.3)、fetch("B", 0.3)，打印结果和耗时
#   b. 写 async def run_concurrent()：用 asyncio.gather 并发两个 fetch，打印结果列表和耗时
#   要求：两个函数各用 time.perf_counter() 计耗时，输出形如
#       [串行] ['A 完成', 'B 完成'] 0.60s
#       [并发] ['A 完成', 'B 完成'] 0.30s
#   最后用 asyncio.run 各跑一次
async def run_serial():
    start = time.perf_counter()
    r1=await fetch("A", 0.3)
    r2=await fetch("B", 0.3)
    result=[r1,r2]
    print(f"[串行] {result} {time.perf_counter() - start:.2f}s")
async def run_concurrent():
    start = time.perf_counter()
    r1,r2 = await asyncio.gather(fetch("A", 0.3), fetch("B", 0.3))
    result=[r1,r2]
    print(f"[并发] {result} {time.perf_counter() - start:.2f}s")
asyncio.run(run_serial())
asyncio.run(run_concurrent())

# 题 2：gather 异常收集
#   写 async def bad(): await asyncio.sleep(0.1); raise ValueError("坏任务")
#   写 async def run_mixed()：gather(fetch("A", 0.2), bad(), fetch("C", 0.1), return_exceptions=True)
#   打印返回列表，并统计：成功几个（str）、失败几个（Exception）
#   期望输出：打印的列表含 'A 完成'、ValueError('坏任务')、'C 完成'；统计 2 成功 1 失败
async def bad():
    await asyncio.sleep(0.1)
    raise ValueError("坏任务")
async def run_mixed():
    result = await asyncio.gather(fetch("A", 0.2), bad(), fetch("C", 0.1), return_exceptions=True)
    success = sum(1 for r in result if not isinstance(r,Exception))
    failure = sum(1 for r in result if isinstance(r,Exception))
    print(result)
    print(f"统计 {success} 成功 {failure} 失败")
asyncio.run(run_mixed())
# 题 3：带超时的 fetch
#   写 async def fetch_with_timeout(name, delay, timeout) -> str：
#   用 asyncio.wait_for 包住 fetch(name, delay)，超时不要抛出，而是返回 f"{name} 超时"
#   验证：写 async def main3()，里面
#     results = await asyncio.gather(fetch_with_timeout("A", 0.1, 0.3),
#                                    fetch_with_timeout("B", 0.5, 0.2))
#     print(results)   # 期望 ['A 完成', 'B 超时']
async def fetch_with_timeout(name,delay,timeout)->str:
    try:
        return await asyncio.wait_for(fetch(name,delay), timeout)
    except asyncio.TimeoutError:
        return f"{name} 超时"

async def main3():
    result = await asyncio.gather(fetch_with_timeout("A", 0.1, 0.3), fetch_with_timeout("B", 0.5, 0.2))
    print(result)
asyncio.run(main3())
