import asyncio
import time

async def hello(name):
    await asyncio.sleep(0.2)
    return f"hello {name}"

coro = hello("小明")
print(type(coro))
print(asyncio.run(coro))

async def fetch(name,delay):
    await asyncio.sleep(delay)
    return f"{name} 完成"

async def serial():
    start =time.perf_counter()
    a = await fetch("A",0.3)
    b = await fetch("B",0.3)
    cost = time.perf_counter()-start
    print(f"[串行] {a} / {b} 耗时 {cost:.2f}s")

async def concurrent():
    start = time.perf_counter()
    result = await asyncio.gather(fetch("A",0.3),fetch("B",0.3))
    cost =time.perf_counter()-start
    print(f"[并发] {result} 耗时 {cost:.2f}s")

asyncio.run(serial())
asyncio.run(concurrent())

async def with_task():
    t1=asyncio.create_task(fetch("A",0.3))
    t2=asyncio.create_task(fetch("B",0.3))
    print("任务已创建，先做别的事")
    await asyncio.sleep(0.05)
    print("等到了:",await t1, await t2)

asyncio.run(with_task())

async def fail():
    await asyncio.sleep(0.1)
    raise ValueError("出错了")

async def main_err():
    try:
        await fail()
    except ValueError as e:
        print(f"捕获: {e}")
asyncio.run(main_err())
async def main_mixed():
    results = await asyncio.gather(fetch("A", 0.2), fail(), return_exceptions=True)
    print(results)          # ['A 完成', ValueError('出错了')]


asyncio.run(main_mixed())
async def slow():
    await asyncio.sleep(2)
    return "done"

async def with_timeout():
    try:
        await asyncio.wait_for(slow(), timeout=0.3)
    except asyncio.TimeoutError:
        print("超时了")

asyncio.run(with_timeout())

async def blocking():
    time.sleep(0.3)
    return "block_sync 完成"

async def block_sync():
    start =time.perf_counter()
    await asyncio.gather(blocking(),fetch("A",0.3))
    print(f"[阻塞] 耗时 {time.perf_counter()-start:.2f}s")

async def block_thread():
    start = time.perf_counter()
    await asyncio.gather(asyncio.to_thread(time.sleep,0.3),fetch("A",0.3))
    print(f"[to_thread] 耗时{time.perf_counter()-start:.2f}s")

asyncio.run(block_sync())
asyncio.run(block_thread())
