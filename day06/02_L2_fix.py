# D6 · L2 改错：3 处错，改对让程序跑通、输出正确
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day06\02_L2_fix.py

from functools import wraps

# ---- 错误 1 ----
# 期望：调用 say_hi() 打印 "[调用] say_hi"、"hi"、"[完成] say_hi"，并返回 "ok"
def log_call(func):
    def wrapper():
        print("[调用]", func.__name__)
        result = func()
        print("[完成]", func.__name__)
        return result
    return wrapper


@log_call
def say_hi():
    print("hi")
    return "ok"


print(say_hi())


# ---- 错误 2 ----
# 期望：add(2, 3) 返回 5，装饰器打印 "[参数] (2, 3)" 和 "[结果] 5"
def log_args(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"[参数] {args}")
        result = func(*args, **kwargs)
        print("[结果]", result)
        return result
    return wrapper


@log_args
def add(a, b):
    return a + b


print(add(2, 3))


# ---- 错误 3 ----
# 期望：调用 hi() 打印 3 次 "hi"
def repeat(times):
    def decorator(func):
        def wrapper():
            for _ in range(times):
                func()
        return wrapper
    return decorator


@repeat(3)
def hi():
    print("hi")


hi()


# ---- 附加题 ----
# 写一个装饰器 show_name(func)：不改变原函数行为，但调用时打印 "正在执行: 函数名"。
# 用 @show_name 装饰 hello()（print("hello")），调用 hello() 应输出两行。
def show_name(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"正在执行: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@show_name
def hello():
    print("hello")

hello()
# print(hello.__name__)