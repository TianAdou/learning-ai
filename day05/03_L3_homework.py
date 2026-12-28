# D5 · L3 从零写（关掉 01_L1_copy.py 再写）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day05\03_L3_homework.py

# 题 1：写函数 total_amount(orders: list[dict[str, int]]) -> int
#       返回所有订单 amount 之和，空列表返回 0
#       orders = [{"amount": 100}, {"amount": 250}, {"amount": 50}]
#       预期：400
#       再写 find_order(order_id: str, orders: list[dict[str, int]]) -> dict | None
#       在 orders 里按 "order_id" 找，找不到返回 None
#       数据加上 order_id 字段自己定，验证找到 / 找不到各一次
def total_amount(orders: list[dict[str, int|str]]) -> int:
    total=0
    for order in orders:
        total +=int( order.get("amount", 0))
    return total
def find_order(order_id:str,orders:list[dict[str,int|str]]) ->dict|None:
    for order in orders:
        if order_id == order.get("order_id"):
            return order
    return None
orders = list[dict[str, int|str]]([{"order_id":"1","amount": 100}, {"order_id":"2","amount": 250}, {"order_id":"3","amount": 50}])
order1 = find_order("1", orders)
order2 = find_order("4", orders)
print(order1)
print(order2)
order = total_amount(orders)
print(order)


# 题 2：写 dataclass Ticket：
#       ticket_id: str，channel: str，status: str = "open"
#       方法 close(self) -> None：status 改成 "closed"
#       方法 __str__ 返回 f"Ticket({ticket_id}, {channel}, {status})"
#       建两张工单，close 第一张，print 两张；再验证两张相同字段的工单 == 为 True
from dataclasses import dataclass
@dataclass
class Ticket:
    ticket_id:str
    channel:str
    status:str="open"
    def close(self)->None:
        self.status = "closed"
    def __str__(self):
        return f"Ticket({self.ticket_id}, {self.channel}, {self.status})"
t1 = Ticket("T001", "app")
t2 = Ticket("T001", "app")
print(t1==t2)
t1.close()
print(t1)
print(t2)

# 题 3：写 dataclass Batch：
#       name: str
#       tickets: list[str] = field(default_factory=list)
#       方法 add(self, ticket_id: str) -> None：追加到 tickets
#       建两个 Batch，往第一个加 "T001"，print 两者的 tickets（应为 ['T001'] []）
from dataclasses import field
@dataclass
class Batch:
    name:str
    tickets:list[str] = field(default_factory=list)
    def add(self, ticket_id: str)->None:
        self.tickets.append(ticket_id)
B1=Batch("b1")
B1.add("T001")
B2 =Batch("b2")
print(B1.tickets)
print(B2.tickets)
