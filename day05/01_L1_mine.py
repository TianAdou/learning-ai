from dataclasses import dataclass, field
from typing import List,Dict,Optional,Union

name:str="小明"
age:int =18
score:list[int,int]=[90,85]
channel_count:dict[str,int]={"app":3,"wechat":3,"phone":1}

def add(a:int,b:int)->int:
    return a+b

print(add(2,3))
print(add.__annotations__)

x:int="hello"
print(x,type(x))
print(add("1","2"))

def find_ticket(ticket_id:str,tickets:list[dict[str,str]])->dict[str,str]|None:
    for t in tickets:
        if t.get("ticket_id")==ticket_id:
            return t
    return None

tickets = [
    {"ticket_id": "T001", "channel": "app", "status": "open"},
    {"ticket_id": "T002", "channel": "wechat", "status": "closed"},
]
print(find_ticket("T001",tickets))
print(find_ticket("T009",tickets))

old:List[int] =[1,2,3]
new:list[int] =[1,2,3]
maybe:Optional[str] =None
either:Union[int,str]="42"
print(old,new,maybe,either)

class TicketOld:
    def __init__(self, ticket_id: str, channel: str, status: str = "open"):
        self.ticket_id = ticket_id
        self.channel = channel
        self.status = status

    def __repr__(self):
        return f"TicketOld({self.ticket_id!r}, {self.channel!r}, {self.status!r})"
    def __eq__(self, other):
        return (self.ticket_id,self.channel,self.status)==(other.ticket_id,other.channel,other.status)

@dataclass
class Ticket:
    ticket_id:str
    channel:str
    status:str="open"

t1 =Ticket("T001","app")
print(t1)
print(t1==Ticket("T001","app"))
print(t1 == Ticket("T001","wechat"))

@dataclass
class Batch:
    name:str
    tags:list[str] = field(default_factory=list)

b1 = Batch("A")
b2 =Batch("B")
b1.tags.append("urgent")
print(b1.tags,b2.tags)
