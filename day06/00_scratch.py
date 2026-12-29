# D6 随堂练习：装饰器（@ 的本质）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day06\00_scratch.py
import functools


# ---------------------------------------------------------------
# 板块 1 练习：函数是一等公民 + 闭包
# ---------------------------------------------------------------
# 1) 写 apply(func, value)，返回 func(value)
#    用 apply(str, 123) 和 apply(len, "abc") 验证
# def apply(func,value):
#     return func(value)
# print(apply(str,123))
# print(apply(len,"abc"))
# # 2) 写 make_multiplier(n)，返回一个函数：接收 x 返回 x * n
# #    double = make_multiplier(2); print(double(5))   # 10
# def make_multiplier(n):
#     return lambda x: x * n
# double = make_multiplier(2)
# print(double(5))

# 3) 写 make_counter()，返回的函数每调用一次返回递增计数（1, 2, 3...）
#    提示：内层函数要改外层变量，需要 nonlocal
# def make_counter():
#     count = 0
#     def add_():
#         nonlocal count
#         count+=1
#         return count
#     return add_
# a = make_counter()
# print(a(),a(),a())
# ---------------------------------------------------------------
# 板块 2 练习：最简单的装饰器
# ---------------------------------------------------------------
# 4) 写 log_call(func)：内层 wrapper 打印 "[调用] 函数名"，调用 func()，
#    打印 "[完成] 函数名"，返回 wrapper
def log_call(func):
    @functools.wraps(func)
    def wrapper():
        print(f"[调用] {func.__name__}")
        result = func()
        print(f"[完成] {func.__name__}")
        return result
    return wrapper
# 5) 用 @log_call 装饰 say_hi()（print("hi"); return "ok"），调用它
@log_call
def say_hi():
    "打招呼"
    print("hi")
    return "ok"
say_hi()
# 6) 再写一个普通函数 bye()，用 bye = log_call(bye) 的写法验证 @ 语法等价于 f = deco(f)
def bye():
    print("bye")
    return "ok"
bye =log_call(bye)
print(bye())

# ---------------------------------------------------------------
# 板块 3 练习：wrapper 透传参数
# ---------------------------------------------------------------
# 7) 写 log_args(func)：wrapper 接 *args, **kwargs，打印参数，
#    调用 func(*args, **kwargs)，打印结果，返回结果
#    用 @log_args 装饰 add(a, b) 验证 add(2, 3) 输出 5
def log_args(func):
    @functools.wraps(func)
    def wrapper(*args,**kwargs):
        print(f'[调用]:{func.__name__}("args":{args},"kwargs":{kwargs})')
        result =func(*args,**kwargs)
        print(f"[返回]{result}")
        return result
    return wrapper
@log_args
def add(a,b):
    "两数相加"
    return a+b
print(add(2,3))
print(add(a=2,b=3))
# ---------------------------------------------------------------
# 板块 4 练习：functools.wraps
# ---------------------------------------------------------------
# 8) print(say_hi.__name__)：不加 wraps 输出什么？加了 @functools.wraps(func) 之后呢？
print(add.__name__)
print(add.__doc__)
# print(say_hi.__name__)
# print(say_hi.__doc__)

# ---------------------------------------------------------------
# 板块 5 练习：带参数的装饰器
# ---------------------------------------------------------------
# 9) 写 repeat(times)：返回装饰器，让被装饰函数执行 times 次
#    @repeat(3) def hi(): print("hi")   → hi() 打印 3 次 "hi"
def repeat(times):
    def decoration(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decoration
@repeat(3)
def hi():
    "打招呼"
    print("hi")
hi()
@repeat(2)
def add(a,b):
    return a+b
print(add(2,3))
