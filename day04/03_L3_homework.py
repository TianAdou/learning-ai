# D4 · L3 从零写（关掉 01_L1_copy.py 再写）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day04\03_L3_homework.py

# 题 1：写类 Book(title, author, price)
#       __str__ 返回 《title》- author
#       实例化两本书，print 它们
class Book:
    def __init__(self,title,author,price):
        self.title =title
        self.author = author
        self.price = price

    def __str__(self):
        return f"《{self.title}》-{self.author}"

book1 = Book("Python Programming", "John Doe", 29.99)
print(book1)
book2 = Book("Learn Python", "Jane Smith", 24.99)
print(book2)

# 题 2：写类 BankAccount：
#       - 实例属性 owner、balance（默认 0）
#       - deposit(amount) 存钱、withdraw(amount) 取钱（余额不足打印提示，不扣钱）
#       - 类属性 total_accounts 统计创建了几个账户
#       建 2 个账户，做 3 次操作，打印余额和 total_accounts
class BankAccount:
    total_account =0
    def __init__(self,owner,balance=0):
        self.owner =owner
        self.balance =balance
        BankAccount.total_account+=1
    def deposit(self,amount):
        self.balance += amount
    def withdraw(self,amount):
        if self.balance <amount:
            print("余额不足")
        else:
            self.balance -= amount
    def __str__(self):
        return f"{self.owner} 的账户，余额为 {self.balance}"
Account1=BankAccount("张三")
Account2 = BankAccount("李四")
Account1.deposit(1000)
Account1.withdraw(500)
Account2.deposit(500)
print(Account1)
print(Account2)
print(BankAccount.total_account)    # 输出 2

# 题 3：写类 TicketStore：
#       - __init__(self, tickets) 保存工单列表
#       - open_ids(self) 返回 status == "open" 的工单号列表（注意用 .get）
#       - add(self, ticket) 追加一张工单
#       用 day02/sample.json 的数据测试：
#       print(store.open_ids())，再 add 一条 open 的，再 print 一次
class TicketStore:
    def __init__(self,tickets):
        self.tickets = tickets
    def open_ids(self):
        return [ticket["ticket_id"] for ticket in self.tickets if ticket.get("status") == "open"]
    def add(self,ticket):
        self.tickets.append(ticket)
import json
with open ("sample.json","r",encoding="utf-8") as f:
    tickets = json.load(f)
store = TicketStore(tickets)
print(store.open_ids())
store.add({"ticket_id": "T008", "status": "open"})
print(store.open_ids())
