# D7 随堂练习：异步 asyncio
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day07\00_scratch.py

import asyncio
import time
from asyncio import to_thread


# ---------------------------------------------------------------
# 板块 1 练习：第一个协程
# ---------------------------------------------------------------
# 1) 写 async def hello(): await asyncio.sleep(0.2) 后 return "hello"
#    用 asyncio.run(hello()) 调用并打印返回值，记录耗时（约 0.2s）
# 2) 写 async def add(a, b): return a + b，用 asyncio.run 调 add(2, 3) 打印 5
# 3) 写完后试着直接调 coro = hello() 不 await，打印 type(coro)（看它是什么）
# async def hello():
#     await asyncio.sleep(0.2)
#     return "hello"
# start = time.perf_counter()
# print(asyncio.run(hello()))
# end = time.perf_counter()
# print(f"耗时: {end - start} 秒")
# async def add(a,b):
#     return a+b
# print(asyncio.run(add(2,3)))
# coro = hello()
# print(type(coro))
# ---------------------------------------------------------------
# 板块 2 练习：并发 gather
# ---------------------------------------------------------------
# 4) 写 async def fetch(name, delay): await asyncio.sleep(delay); return f"{name} 完成"
#    a. 在 async def main_serial() 里串行 await fetch("A", 0.3) 和 fetch("B", 0.3)，
#       打印两个结果和耗时（约 0.6s）
#    b. 在 async def main_gather() 里用 asyncio.gather(fetch("A", 0.3), fetch("B", 0.3))，
#       打印结果列表和耗时（约 0.3s）

async def fetch(name,delay):
    await  asyncio.sleep(delay)
    return f"{name} 完成"
async def main_serial():
    f1=await fetch("A", 0.3)
    f2=await fetch("B", 0.3)
    return [f1, f2]
start = time.perf_counter()
print(asyncio.run(main_serial()))
end = time.perf_counter()
print(f"耗时: {end - start:.2f} 秒")
async def main_gather():
    result =await asyncio.gather(
        fetch("A", 0.3),
        fetch("B", 0.3)
    )
    return result
start2 = time.perf_counter()
print(asyncio.run(main_gather()))
end2 = time.perf_counter()
print(f"耗时: {end2 - start2:.2f} 秒")

# 5) 在 async def main_task() 里用 asyncio.create_task 把 fetch("A", 0.3)、fetch("B", 0.3)
#    建成任务 t1、t2，先 print("任务已创建")，再 await t1 / await t2 打印结果
async def main_task():
    t1=asyncio.create_task(fetch("A", 0.3))
    t2=asyncio.create_task(fetch("B", 0.3))
    print("任务已创建")
    r1 = await t1
    r2 = await t2
    print(r1,r2)
asyncio.run(main_task())
# ---------------------------------------------------------------
# 板块 3 练习：异常与超时
# ---------------------------------------------------------------
# 6) 写 async def fail(): await asyncio.sleep(0.1); raise ValueError("出错了")
#    a. try/except 包 await fail()，打印 "捕获:", e
#    b. asyncio.gather(fetch("A", 0.2), fail(), return_exceptions=True)
#       打印返回列表，看看失败的那个位置是什么
async def fail():
    await asyncio.sleep(0.1)
    raise ValueError("出错了")
async def main():
    try:
        await fail()
    except ValueError as e:
        print("捕获:", e)
    result = await asyncio.gather(fetch("A", 0.2), fail(), return_exceptions=True)
    print(result)

asyncio.run(main())
# 7) 写 async def slow(): await asyncio.sleep(2); return "done"
#    用 asyncio.wait_for(slow(), timeout=0.3) 包住，捕获 asyncio.TimeoutError 打印 "超时了"
async def slow():
    await asyncio.sleep(2)
    return "done"
async def main():
    try:
        r = await asyncio.wait_for(slow(), timeout=0.3)
        print(r)
    except asyncio.TimeoutError:
        print("超时了")
asyncio.run(main())
# ---------------------------------------------------------------
# 板块 4 练习：阻塞陷阱
# ---------------------------------------------------------------
# 8) a. 写 async def block_sync(): time.sleep(0.3); return "block_sync 完成"
#       并发 gather(block_sync(), fetch("A", 0.3)) 打印耗时（约 0.6s）
#    b. 写 async def block_async(): await asyncio.sleep(0.3); return "block_async 完成"
#       并发 gather(block_async(), fetch("A", 0.3)) 打印耗时（约 0.3s）
async def block_sync():
    time.sleep(0.3)
    # await asyncio.to_thread(time.sleep, 0.3)
    return "block_sync 完成"
async def main():
    t0 =time.perf_counter()
    # result = await asyncio.gather(block_sync(), fetch("A", 0.3))
    result = await asyncio.gather(block_sync(), fetch("A", 0.3))
    print(result)
    print(f"耗时: {time.perf_counter() - t0:.2f} 秒")
asyncio.run(main())
# 9) 用 asyncio.to_thread(time.sleep, 0.3) 替代 time.sleep 再跑一次：
#    gather(asyncio.to_thread(time.sleep, 0.3), fetch("A", 0.3)) 打印耗时（约 0.3s）

# ---------------------------------------------------------------
# 板块 5 练习：综合小练
# ---------------------------------------------------------------
# 10) 写 async def process(ticket_id): await asyncio.sleep(0.1); return f"处理 {ticket_id}"
#     用 gather 并发处理 ["T001", "T003", "T004", "T005"]，打印结果列表
# 11) 在 10 的基础上加一个会抛 ValueError("坏工单") 的协程，
#     用 gather(..., return_exceptions=True)，统计成功几个、失败几个
async def process(ticket_id):
    await asyncio.sleep(0.1)
    return f"处理 {ticket_id}"
async def wrong():
    raise ValueError("坏工单")
async def main():
    results = await asyncio.gather(
        process("T001"), process("T003"), process("T004"), process("T005"), wrong(),return_exceptions=True
    )
    print(results)
    ok =sum(1 for r in results if not isinstance(r, Exception))
    fail =sum(1 for r in results if isinstance(r, Exception))
    print(f"成功: {ok}, 失败: {fail}")
asyncio.run(main())