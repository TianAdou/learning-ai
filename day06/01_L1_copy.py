# D6 · 装饰器（@ 的本质）· L1 跟打示例
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day06\01_L1_copy.py

import time
from functools import wraps

# ---- 1. 函数是一等公民 ----
def shout(text):
    return text.upper()


def apply(func, value):
    return func(value)


print(apply(shout, "hello"))   # HELLO
print(apply(len, "hello"))     # 5

# ---- 2. 闭包：外层函数返回内层函数，内层记住外层变量 ----
def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply


double = make_multiplier(2)
print(double(5))               # 10


def make_counter():
    count = 0
    def counter():
        nonlocal count
        count += 1
        return count
    return counter


c = make_counter()
print(c(), c(), c())           # 1 2 3

# ---- 3. 最简单的装饰器 ----
def log_call(func):
    def wrapper():
        print(f"[调用] {func.__name__}")
        result = func()
        print(f"[完成] {func.__name__}")
        return result
    return wrapper


@log_call
def say_hi():
    print("hi")
    return "ok"


print(say_hi())                # [调用]...[完成]... ok
# @log_call 等价于：say_hi = log_call(say_hi)

# ---- 4. wrapper 透传参数 + functools.wraps ----
def log_args(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[参数] args={args} kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[结果] {result}")
        return result
    return wrapper


@log_args
def add(a, b):
    return a + b


print(add(2, 3))               # [参数] args=(2, 3) kwargs={} / [结果] 5 / 5
print(add.__name__)            # add  ← wraps 保住了原函数名

# ---- 5. 带参数的装饰器：三层 ----
def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator


@repeat(3)
def hi():
    print("hi")


hi()                           # hi 打印 3 次

# ---- 6. 实际应用：计时 ----
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        cost = time.perf_counter() - start
        print(f"[计时] {func.__name__} {cost:.4f}s")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))


print(slow_sum(200000))        # [计时] slow_sum 0.00xxs 然后打印数字
