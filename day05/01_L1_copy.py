# D5 · 类型注解 + dataclass · L1 跟打示例
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day05\01_L1_copy.py

from dataclasses import dataclass, field
from typing import List, Dict, Optional, Union

# ---- 1. 变量注解与函数注解 ----
name: str = "小明"
age: int = 18
scores: list[int] = [90, 85]
channel_count: dict[str, int] = {"app": 3, "wechat": 3, "phone": 1}


def add(a: int, b: int) -> int:
    return a + b


print(add(2, 3))              # 5
print(add.__annotations__)    # {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}

# 注解不校验：Python 运行时不管
x: int = "hello"
print(x, type(x))             # hello <class 'str'>
print(add("1", "2"))          # 12  ← 字符串拼接，不报错

# ---- 2. 容器 / 可选 / 联合 ----
def find_ticket(ticket_id: str, tickets: list[dict[str, str]]) -> dict[str, str] | None:
    for t in tickets:
        if t.get("ticket_id") == ticket_id:
            return t
    return None


tickets = [
    {"ticket_id": "T001", "channel": "app", "status": "open"},
    {"ticket_id": "T002", "channel": "wechat", "status": "closed"},
]
print(find_ticket("T001", tickets))   # {'ticket_id': 'T001', 'channel': 'app', 'status': 'open'}
print(find_ticket("T999", tickets))   # None

# typing 旧写法，和上面新写法等价
old: List[int] = [1, 2, 3]
new: list[int] = [1, 2, 3]
maybe: Optional[str] = None
either: Union[int, str] = "42"
print(old, new, maybe, either)        # [1, 2, 3] [1, 2, 3] None 42

# ---- 3. 手写类 vs @dataclass ----
# 手写版：__init__ / __repr__ / __eq__ 全要自己写
class TicketOld:
    def __init__(self, ticket_id: str, channel: str, status: str = "open"):
        self.ticket_id = ticket_id
        self.channel = channel
        self.status = status

    def __repr__(self):
        return f"TicketOld({self.ticket_id!r}, {self.channel!r}, {self.status!r})"

    def __eq__(self, other):
        return (self.ticket_id, self.channel, self.status) == (other.ticket_id, other.channel, other.status)


# dataclass 版：只写字段和类型，三个方法自动生成
@dataclass
class Ticket:
    ticket_id: str
    channel: str
    status: str = "open"


t1 = Ticket("T001", "app")
print(t1)                              # Ticket(ticket_id='T001', channel='app', status='open')
print(t1 == Ticket("T001", "app"))     # True   ← 自动按字段比较
print(t1 == Ticket("T001", "wechat"))  # False

# ---- 4. dataclass 可变默认值：field(default_factory=list) ----
@dataclass
class Batch:
    name: str
    tags: list[str] = field(default_factory=list)   # 每个实例新建一个列表


b1 = Batch("A")
b2 = Batch("B")
b1.tags.append("urgent")
print(b1.tags, b2.tags)    # ['urgent'] []  ← 互不影响

# 写成 tags: list[str] = [] 会报错：
# ValueError: mutable default <class 'list'> for field tags is not allowed: use default_factory
