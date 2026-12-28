# D5 板块1 随堂练习：类型注解
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day05\00_scratch.py

# # 练习1：给下面三个变量加类型注解（值不变）
# name: str = "小明"
# age: int = 18
# scores: list[int] = [90, 85]
#
# # 练习2：写函数 add(a, b)，参数和返回值都加 int 注解
#
# def add(a: int, b: int) -> int:
#     return a+b
#
# # 练习3：取消下面注释，看注解存在哪个属性里
# print(add.__annotations__)
#
# # 练习4：故意传字符串，先预测结果再取消注释运行
# print(add("1", "2"))
#
# # 练习5：先预测能不能跑，再取消注释验证
# x: int = "abc"
# print(x, type(x))
#
#
# # ---------------------------------------------------------------
# # 板块 2 练习：容器类型注解
# # ---------------------------------------------------------------
# # 6) 给 tickets 加注解：列表里是字典，键值都是字符串
# tickets:list[dict[str,str]] = [
#     {"ticket_id": "T001", "channel": "app", "status": "open"},
# ]
#
# # 7) 给 channel_count 加注解：字符串 -> 整数
# channel_count :dict[str,int]= {"app": 3, "wechat": 3, "phone": 1}
#
# # 8) 补全 find_ticket 的注解：找不到返回 None，读到返回 dict（键值都是 str）
# def find_ticket(ticket_id: str, tickets:list[dict[str,str]]) -> dict[str,str] | None:
#     for t in tickets:
#         if t["ticket_id"] == ticket_id:
#             return t
#     return None
#
# # 9) 把旧写法改成新写法（写在每个注释后面）：
# # List[int]        -> list[int]
# # Dict[str, int]   -> dict[str,int]
# # Optional[str]    -> str|None


# ---------------------------------------------------------------
# 板块 4 练习：@dataclass 基础
# ---------------------------------------------------------------
from dataclasses import dataclass, field

# 10) 把下面这个类改成 @dataclass 版本：
#     字段 ticket_id: str、channel: str、status: str = "open"
#     改成 dataclass 后，__init__ / __repr__ / __eq__ 都不用自己写
# class Ticket:
#     def __init__(self, ticket_id, channel, status="open"):
#         self.ticket_id = ticket_id
#         self.channel = channel
#         self.status = status
#
# 你的 dataclass 版本写在这里：
@dataclass
class Ticket:
    ticket_id:str
    channel:str
    status:str="open"

# 11) 创建 t = Ticket("T001", "app")，print(t)，观察自动生成的 __repr__
t = Ticket("T001","app")
print(t)
# 12) 再建 t2 = Ticket("T001", "app")，print(t == t2)，观察自动生成的 __eq__
t2 = Ticket("T001","app")
print(t == t2)
# 13) print(Ticket("T001"))  少传一个参数会怎样？先预测再跑
# print(Ticket("T001"))

# ---------------------------------------------------------------
# 板块 5 练习：dataclass 的可变默认值
# ---------------------------------------------------------------
# 14) 写一个带 tags: list[str] = [] 的 dataclass，建两个对象，往第一个 append，
# #     先预测第二个会不会跟着变，再跑
# @dataclass
# class Tags:
#     tags:list[str]= field(default_factory=list)
# t1 = Tags()
# t1.tags.append("new")
# t2=Tags()
# print(t2)
# 15) 改成 field(default_factory=list)，验证 b1.tags is not b2.tags
@dataclass
class Tags:
    tags:list[str]= field(default_factory=list)
t1 = Tags()
t1.tags.append("new")
t2=Tags()
print(t1.tags is not t2.tags)
# 16) 字段顺序：先写有默认值的、再写没默认值的，跑一下看报什么错
#报错：TypeError
