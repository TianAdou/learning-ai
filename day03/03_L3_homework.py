# day03/03_L3_homework.py
# L3 从零写：关掉 01_L1_copy.py，不许回头看
# 运行（根目录）：.venv\Scripts\python.exe day03\03_L3_homework.py
# 规则：变量名有意义，每段至少 1 行注释，卡 10 分钟再看提示

# ============================================================
# 题 1 默认参数 + 关键字参数（基础）
# 写函数 greet(name, title="同学")，返回 "你好，{title}{name}"
#   greet("小明")               -> "你好，同学小明"
#   greet("小明", "先生")       -> "你好，先生小明"
#   greet("小明", title="经理") -> "你好，经理小明"
# 然后：把 greet 的默认参数写反（def greet(title="同学", name)）会怎样？跑一下看报错，写在注释里
# ============================================================
def greet(name,title="同学"):
    return f"你好，{title}{name}"
print(greet("小明"))
print(greet("小明","先生"))
print(greet("小明",title="经理"))
#SyntaxError: parameter without a default follows parameter with a default
# ============================================================
# 题 2 *args 与 **kwargs（进阶）
# 2.1 写 sum_positive(*args)：返回所有正数之和（忽略 <= 0 的数）
#     sum_positive(1, -2, 3, 0, 4) -> 8
# 2.2 写 build_ticket(ticket_id, **kwargs)：返回 {"ticket_id": ticket_id, ...kwargs}
#     build_ticket("T100", channel="app", status="open")
#     -> {'ticket_id': 'T100', 'channel': 'app', 'status': 'open'}
# ============================================================
def sum_positive(*args):
    return sum(arg for arg in args if arg>0)
print(sum_positive(1, -2, 3, 0, 4))

def build_ticket(ticket_id,**kwargs):
    ticket={"ticket_id":ticket_id}
    ticket.update(kwargs)
    return ticket
print(build_ticket("T100", channel="app", status="open"))


# ============================================================
# 题 3 返回多值 + 作用域（挑战）
# 3.1 写 analyze(nums)：返回 (最小值, 最大值, 平均值) 三个值
#     调用方用三个变量接住，打印 analyze([2, 8, 5]) -> 2 8 5.0
# 3.2 定义全局变量 call_count = 0，写函数 count_calls()：每次调用 +1 并返回当前值
#     调用 3 次，最后打印 call_count 应该等于 3（必须用 global）
# ============================================================
def analyze(nums):
    return min(nums), max(nums), sum(nums) / len(nums)
x,y,z = analyze([2, 8, 5])
print(x,y,z)

call_count = 0
def count_calls():
    global call_count
    call_count+=1
    return call_count
count_calls()
count_calls()
count_calls()
print(call_count)
