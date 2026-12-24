# day03/01_L1_copy.py
# D3 函数进阶：默认参数 / 陷阱 / *args / **kwargs / 返回多值 / 作用域
# 运行（在 Learning-AI 根目录）：
#   .venv\Scripts\python.exe day03\01_L1_copy.py

# ============================================================
# 1. 默认参数：调用时不给就用默认值
# ============================================================

def send_notice(user, channel="app"):
    """给用户发通知；channel 不传时默认走 app"""
    return f"已通过 {channel} 通知 {user}"

print("--- 1. 默认参数 ---")
print(send_notice("小明"))                 # 不传 -> 用默认值 "app"
print(send_notice("小明", "sms"))          # 传了 -> 覆盖默认值
print(send_notice("小明", channel="mail")) # 关键字传参：点名给 channel 赋值

# 规则：带默认值的参数必须放在不带默认值的参数右边
# def bad(a=1, b):  # 会报 SyntaxError: non-default argument follows default argument
#     pass

# ============================================================
# 2. 默认参数陷阱（重点）：默认值只在定义函数时创建一次
# ============================================================

def add_wrong(item, box=[]):      # 危险：所有调用共用同一个列表 box
    box.append(item)
    return box

print("--- 2. 默认参数陷阱 ---")
print(add_wrong(1))               # [1]
print(add_wrong(2))               # [1, 2] <- 不是 [2]！

def add_right(item, box=None):     # 正确：默认值用 None，函数里每次新建列表
    if box is None:
        box = []
    box.append(item)
    return box

print(add_right(1))               # [1]
print(add_right(2))               # [2] <- 每次都是新列表

# ============================================================
# 3. *args：接任意多个位置参数，装成元组
# ============================================================

def sum_all(*args):
    total = 0
    for n in args:
        total += n
    return total

print("--- 3. *args ---")
print(sum_all(1, 2, 3))           # 6
print(sum_all(10, 20, 30, 40))    # 100
print(type(sum_all(1)), sum_all())  # <class 'tuple'> 0

# ============================================================
# 4. **kwargs：接任意多个关键字参数，装成字典
# ============================================================

def make_order(order_id, **kwargs):
    order = {"order_id": order_id}
    order.update(kwargs)          # 把 kwargs 里的键值对塞进 order
    return order

print("--- 4. **kwargs ---")
print(make_order("A001", amount=120, status="已支付"))
print(make_order("A002"))         # 只有 order_id

# *args 与 **kwargs 同时用：顺序固定为 普通参数 -> *args -> **kwargs

def log_event(*args, **kwargs):
    print("位置参数:", args, "关键字参数:", kwargs)

log_event(1, 2, x=3)

# ============================================================
# 5. 返回多个值：本质是返回一个元组，调用方解包
# ============================================================

def min_max(nums):
    return min(nums), max(nums)   # 返回的是 (最小值, 最大值) 元组

print("--- 5. 返回多值 ---")
low, high = min_max([3, 1, 9, 5])  # 解包：两个变量接住元组
print(low, high)                   # 1 9
res = min_max([3, 1, 9, 5])
print(res, type(res))              # (1, 9) <class 'tuple'>

# ============================================================
# 6. 作用域：函数内赋值默认是局部变量
# ============================================================

counter = 0                        # 全局变量

# 反例（故意注释掉，调用会抛 UnboundLocalError）：
# def bump_wrong():
#     counter = counter + 1      # 没声明 global -> Python 认为 counter 是局部变量，读时未赋值

def bump():
    global counter                 # 声明：我要改的是外面那个 counter
    counter += 1

print("--- 6. 作用域 ---")
print("调用前:", counter)
bump()
bump()
print("调用后:", counter)

def outer():
    name = "外层"
    def inner():
        return "我是" + name       # 内层能读外层变量（闭包）
    return inner()

print(outer())

# ============================================================
# 7. 函数作参数 / lambda 一句话函数
# ============================================================

def apply(nums, func):
    """对 nums 里每个元素套用 func，返回新列表"""
    return [func(n) for n in nums]

print("--- 7. 函数作参数 & lambda ---")
print(apply([1, 2, 3], lambda n: n * 10))   # [10, 20, 30]
print(apply([1, 2, 3], lambda n: n + 1))    # [2, 3, 4]
