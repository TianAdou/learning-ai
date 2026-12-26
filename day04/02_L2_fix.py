# D4 · L2 改错：3 处错，改对让程序跑通、输出正确
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day04\02_L2_fix.py

# ---- 错误 1 ----
class Order:
    def __init__(self, order_id, amount):
        self.order_id = order_id
        self.amount = amount

    def summary(self):
        return f"{self.order_id}: {self.amount}"


o = Order("A001", 120)
print(o.summary())        # 期望：A001: 120


# ---- 错误 2 ----
class Price:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return f"{self.value}"      # 期望 print 出 120


p = Price(120)
print(p)


# ---- 错误 3 ----
class Cart:
    def __init__(self):
        self.items=[]# 期望 c1 和 c2 各自独立

    def add(self, name):
        self.items.append(name)


c1 = Cart()
c2 = Cart()
c1.add("苹果")
print(c1.items, c2.items)      # 期望 ['苹果'] []


# ---- 附加题 ----
# 写一个 Ticket 类：
#   __init__(self, ticket_id, status="open")
#   方法 close(self) 把 status 改成 "closed"
#   __str__ 返回 f"[{self.status}] {self.ticket_id}"
# 实例化一张工单，print 两次（close 前、close 后）
class Ticket:
    def __init__(self,ticket_id,status="open"):
        self.ticket_id=ticket_id
        self.status = status
    def close(self):
        self.status = "closed"

    def __str__(self):
        return f"[{self.status}]{self.ticket_id}"

ticket = Ticket("T001")
print(ticket)
ticket.close()
print(ticket)
