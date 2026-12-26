# D4 · 类与对象 · L1 跟打示例
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day04\01_L1_copy.py

# ---- 1. 定义类：__init__ 与 self ----
class Ticket:
    """一张客服工单"""

    def __init__(self, ticket_id, channel, status="open"):
        # self 就是「正在被操作的那个实例」
        self.ticket_id = ticket_id      # 实例属性
        self.channel = channel
        self.status = status

    def summary(self):
        # 方法第一个参数永远是 self，调用时不用传
        return f"{self.ticket_id} | {self.channel} | {self.status}"

    def close(self):
        self.status = "closed"          # 方法里改自己的属性

    def __str__(self):
        # print(实例) 时自动调用，必须返回字符串
        return f"Ticket({self.ticket_id})"


t1 = Ticket("T001", "app")
t2 = Ticket("T002", "wechat", "closed")

print(t1.ticket_id)          # T001
print(t1.summary())          # T001 | app | open
t1.close()
print(t1.summary())          # T001 | app | closed
print(t2.summary())          # T002 | wechat | closed  ← t1.close() 不影响 t2
print(t1)                    # Ticket(T001)  ← __str__ 生效

# ---- 2. 类属性 vs 实例属性 ----
class TicketCounter:
    total = 0                   # 类属性：所有实例共享一份

    def __init__(self):
        self.count = 0          # 实例属性：每个实例各有一份

    def add(self):
        self.count += 1

c1 = TicketCounter()
c2 = TicketCounter()
c1.add()
c1.add()
print(c1.count, c2.count)    # 2 0  ← 实例属性互不影响
print(TicketCounter.total)   # 0    ← 类属性没人改过

# ---- 3. 类属性的坑：可变对象被所有实例共享 ----
class BadBatch:
    items = []                  # 类属性，所有实例共用同一个列表

    def add(self, x):
        self.items.append(x)    # 没有 self.items = ...，所以改的是类属性

b1 = BadBatch()
b2 = BadBatch()
b1.add("A001")
print(b2.items)              # ['A001']  ← b2 也看到了！

# 正确做法：把列表放进 __init__，变成实例属性
class GoodBatch:
    def __init__(self):
        self.items = []         # 每个实例各建一个列表

    def add(self, x):
        self.items.append(x)

g1 = GoodBatch()
g2 = GoodBatch()
g1.add("A001")
print(g1.items, g2.items)    # ['A001'] []

# ---- 4. 用类属性统计实例个数 ----
class Account:
    total_accounts = 0

    def __init__(self, owner):
        self.owner = owner
        Account.total_accounts += 1     # 改类属性要写类名

a1 = Account("小明")
a2 = Account("小红")
print(Account.total_accounts)          # 2
