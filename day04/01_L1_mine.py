class Ticket:
    def __init__(self,ticket_id,channel,status="open"):
        self.ticket_id =ticket_id
        self.channel = channel
        self.status  = status

    def summary(self):
        return f"{self.ticket_id}|{self.channel}|{self.status}"

    def close(self):
        self.status ="closed" #方法自己的属性

    def __str__(self):
        return f"Ticket({self.ticket_id})"

t1 =Ticket("T001","app")
t2 =Ticket("T002","wechat","closed")

print(t1.ticket_id)
print(t1.summary())
t1.close()
print(t1.summary())
print(t2.summary())
print(t1)

class TicketCounter:
    total = 0

    def __init__(self):
        self.count=0

    def add(self):
        self.count +=1

c1 =TicketCounter()
c2 = TicketCounter()
c1.add()
c1.add()
print(c1.count,c2.count)
print(TicketCounter.total)

class BadBatch:
    items=[]

    def add(self,x):
        self.items.append(x)

b1 =BadBatch()
b2=BadBatch()
b1.add("A001")
print(b2.items)

class GoodBatch:
    def __init__(self):
        self.items =[]

    def add(self,x):
        self.items.append(x)

g1 = GoodBatch()
g2 =GoodBatch()
g1.add("A001")
print(g1.items,g2.items)

class Account:
    total_accounts =0

    def __init__(self,owner):
        self.owner = owner
        Account.total_accounts+=1
a1 = Account("小明")
a2 = Account("小红")
print(Account.total_accounts)

