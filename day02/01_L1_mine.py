import  json

with open("hello.txt","w",encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

with open("hello.txt","r",encoding ="utf-8") as f:
    text = f.read()
print(text)

with open("hello.txt","r",encoding="utf-8") as f:
    lines =f.readlines()
print(lines)

with open("hello.txt","r",encoding="utf-8") as f:
    for line in f:
        print(line.strip())

order = {"order_id": "A001", "status": "已支付", "amount": 120}
text =json.dumps(order)
print(text)
print(json.dumps(order,ensure_ascii=False))

back = json.loads(text)
print(back["amount"])

with open("order.json","w",encoding="utf-8") as f:
    json.dump(order,f,ensure_ascii=False,indent =2)

with open("order.json","r",encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded)

with open("orders.json","r",encoding="utf-8") as f:
    data =json.load(f)

orders = data["orders"]
print("订单总数：",len(orders))

count={}
total =0
for o in orders:
    s=o["status"]
    count[s] = count.get(s,0)+1
    total+=o["amount"]
print(count)
print("总金额:",total)

try:
    with open("not_exist.json","r",encoding="utf-8") as f:
        json.load(f)
except FileNotFoundError:
    print("文件不存在，已跳过")

try:
    json.loads("不是合法的json")
except json.JSONDecodeError:
    print("JSON格式错误")

try:
    print(order[0]["discount"])
except KeyError:
    print("字段缺失，discount")

print("程序没有崩，继续往下执行")
