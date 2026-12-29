# D6 · L3 从零写（关掉 01_L1_copy.py 再写）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day06\03_L3_homework.py
import time;
from functools import wraps

time.perf_counter()
# 题 1：写 timer 装饰器
#   调用时打印： "[计时] 函数名 0.0000s"（4 位小数），返回原函数的结果
#   用 @timer 装饰 slow_sum(n) = sum(range(n))，调用 slow_sum(200000) 验证
#   提示：import time; time.perf_counter()
def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"[计时] {func.__name__} {end - start:.4f}s")
        return result
    return wrapper
@timer
def slow_sum(n):
    return sum(range(n))
print(slow_sum(200000))

# 题 2：写 retry(times) 装饰器（带参数）
#   被装饰函数抛异常时重试，最多重试 times 次；成功返回结果
#   全部失败：把最后一次的异常继续抛出
#   用 @retry(3) 装饰一个"前两次抛异常、第三次成功"的函数验证
#   提示：模块级字典记录每个函数已失败次数即可
def retry(times):
    def decoration(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_error=None
            for i in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_error = e
                    print(f"Attempt {i+1} failed: {e}")
            raise last_error
        return wrapper
    return decoration
# 题 2 验证 1：前两次抛异常，第三次成功
attempts = {"n": 0}

@retry(3)
def flaky():
    attempts["n"] += 1
    if attempts["n"] < 3:
        raise ValueError(f"第 {attempts['n']} 次调用失败")
    return "ok"

print(flaky())
# 题 2 验证 2：全部失败，抛出最后一次的异常
@retry(2)
def always_fail():
    raise ValueError("总是失败")

try:
    always_fail()
except ValueError as e:
    print("最终异常:", e)
# 题 3：写 count_calls 装饰器
#   每调用一次被装饰函数，调用次数 +1，记在 func.count 上（初始 0）
#   用 @count_calls 装饰 hi()（print("hi")），调 3 次后 print(hi.count) 应为 3
#   提示：wrapper.count = 0; wrapper.count += 1
def count_calls(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        wrapper.count += 1
        return wrapper.count
    wrapper.count=0
    return wrapper
@count_calls
def hi():
    print("hi")

hi()
hi()
hi()
print(hi.count)