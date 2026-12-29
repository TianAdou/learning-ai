import time
from functools import wraps

def shout(text):
    return text.upper()

def apply(func,value):
    return func(value)

print(apply(shout,"hello"))
print(apply(len,"hello"))

def make_multiplier(n):
    def multiply(x):
        return x*n
    return multiply

double = make_multiplier(2)
print(double(5))

def make_counter():
    count=0
    def counter():
        nonlocal count
        count+=1
        return count
    return counter

c = make_counter()
print(c(),c(),c())

def log_call(func):
    def wrapper():
        print(f"[调用] {func.__name__}")
        result=func()
        print(f"[完成] {func.__name__}")
        return result
    return wrapper

@log_call
def say_hi():
    print("hi")
    return "ok"

print(say_hi())
def log_args(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        print(f"[参数] args={args} kwargs={kwargs}")
        result=func(*args,**kwargs)
        print(f"[结果] {result}")
        return result
    return wrapper

@log_args
def add(a, b):
    return a + b

print(add(2, 3))               # [参数] args=(2, 3) kwargs={} / [结果] 5 / 5
print(add.__name__)

def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            result =None
            for _ in range(times):
                result = func(*args,**kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def hi():
    print("hi")

hi()

def timer(func):
    @wraps(func)
    def wrapper(*args,**kwargs):
        start =time.perf_counter()
        result =func(*args,**kwargs)
        cost =time.perf_counter()-start
        print(f"[计时] {func.__name__} {cost:.4f}s")
        return result
    return wrapper


@timer
def slow_sum(n):
    return sum(range(n))

print(slow_sum(200000))
