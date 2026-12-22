student ={
    "name":"小明",
    "age":20,
    "scores":[88,92,75]
}
print(student["name"])
print(student.get("age"))
print(student.get("gender","未知"))

student["city"]="上海"
student["age"]=21
del student["scores"]
print(student)

person ={"name":"小红","age":18,"city":"北京"}

for k in person:
    print(k)

for k,v in person.items():
    print(f"{k}={v}")

print(list(person.keys()))
print(list(person.values()))

d = {"a":1,"b":2}
d10 ={k:v*10 for k,v in d.items()}
print(d10)

scores = {"语文": 88, "数学": 95, "英语": 72, "物理": 90}
good ={k:v for k,v in scores.items() if v>=90}
print(good)

filp = {v:k for k,v in scores.items()}
print(filp)

orders = [
    {"order_id": "A001", "status": "已支付", "amount": 120},
    {"order_id": "A002", "status": "已取消", "amount": 300},
    {"order_id": "A003", "status": "已支付", "amount": 80},
]
print(orders[0]["amount"])

count ={}
for o in orders:
    s = o["status"]
    count[s]=count.get(s,0)+1
print(count)

paid =[o for o in orders if o["status"]=="已支付"]
print(len(paid))