# D5 · L2 改错：3 处错，改对让程序跑通、输出正确
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day05\02_L2_fix.py

from dataclasses import dataclass
from dataclasses import field

# ---- 错误 1 ----
# 期望：print 出 Ticket(ticket_id='T001', channel='app')
@dataclass
class Ticket:
    ticket_id: str
    channel: str


t = Ticket("T001", "app")
print(t)


# ---- 错误 2 ----
# 期望：b1.tags 是 ['x']，b2.tags 是 []（互不影响）
@dataclass
class Batch:
    name: str
    tags: list[str] = field(default_factory=list)


b1 = Batch("A")
b2 = Batch("B")
b1.tags.append("x")
print(b1.tags, b2.tags)


# ---- 错误 3 ----
# 期望：print 出 {'ticket_id': 'T001', 'channel': 'app'}（找不到返回 None）
def find_ticket(ticket_id: str, tickets: list[dict]) -> dict|None:
    for ticket in tickets:
        if ticket.get("ticket_id") == ticket_id:
            return ticket
    return None


tickets = [{"ticket_id": "T001", "channel": "app"}]
print(find_ticket("T001", tickets))


# ---- 附加题 ----
# 写一个 dataclass Order：
#   order_id: str，amount: int，note: str = ""
# 实例化两个 Order（一个不传 note），print 它们，再打印它们是否相等
@dataclass
class Order:
    order_id:str
    amount:int
    note:str=""

order1=Order("O001",100)
order2 =Order("O002",200,"good")
print(order1)
print(order2)
print(order1==order2)
