class Ticket:
    def __init__(self,ticket_id,channel,status="open"):
        self.ticket_id=ticket_id
        self.channel = channel
        self.status = status

    def summary(self):
        return f"{self.ticket_id}|{self.channel}|{self.status}"

    def __str__(self):
        return f"Ticket({self.ticket_id},{self.channel},{self.status})"
        # return 123

    def close(self):
        self.status = "closed"
t1=Ticket("T001","app")
print(t1)
class TicketCounter:
    total = 0
    def __init__(self):#只在实例化的时候运行一次
        self.count=0
    def add(self):
        self.count+=1

class GoodBatch:
    items=[]
    def add(self,x):
        self.items.append(x)

class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y

    def __repr__(self):
        return f"Point({self.x},{self.y})"
print([Point(1,2),Point(3,4)])
print(Point(1,2),Point(3,4))
print({Point(1,2),Point(3,4)})