# student={
#     "name":"leno",
#     "age":20,
#     "score":[88,92,75]
# }
#
# print(student["name"])
# print(student.get("name"))
# print(student["gender"])
#
# student["city"]="shanghai"
# student["age"]=21
# del student["score"]
# print(student)
#
# person = {"name": "小红", "age": 18, "city": "北京"}
#
# for k in person:
#     print(k)
#
# for k,v in person.items():
#     print(f"{k}={v}")
#
# print(list(person.keys()))
# print(list(person.values()))

# d = {"a":1,"b":2}
# d_plus={k:v+1 for k,v in d.items()}
# scores = {"语文": 88, "数学": 95, "英语": 72, "物理": 90}
# scores_plus ={k:v for k,v in scores.items() if v>=90}
# scores2={v:k for k,v in scores.items()}
# print(scores2)
#
# orders = [
#     {"order_id": "A001", "status": "已支付", "amount": 120},
#     {"order_id": "A002", "status": "已取消", "amount": 300},
#     {"order_id": "A003", "status": "已支付", "amount": 80},
# ]
# for o in orders:
#     print(o["order_id"],o["amount"])
#
# count ={}
# for o in orders:
#     s =o["status"]
#     count[s]=count.get(s,0)+1
# print(count)
#
# overall= 0
# for o in orders:
#     if o["status"]=="已支付":
#         overall+=o["amount"]
# print(overall)

# c={}
# print(c.get("x"))
# print(c.get("x",0))
# c["x"]=5
# print(c.get("x",0))
#
# count ={}
# colors = ["红", "蓝", "红", "绿", "蓝", "红"]
# for color in colors:
#     count[color]=count.get(color,0)+1
#
# print(count)
c = {}
# 第二条：会报什么？
# c["红"] = c.get("红") + 1
# 原错 1
user = {"name": "小明", "age": 20}
# print(user[name])

# # 原错 2
# for k, v in user:
#     print(k, v)

# # 原错 3
scores = {"语文": 88, "数学": 95, "英语": 72}
high = {k: v for k, v in scores if v >= 90}
print(high)

