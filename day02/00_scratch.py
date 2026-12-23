# with open("demo.txt","w",encoding="utf-8") as f:
#     f.write("第一行\n")
#     f.write("第二行\n")
#     f.write("第三行\n")
#
# with open("demo.txt","r",encoding="utf-8") as f:
#    text = f.read()
#    print(text)
#
# with open("demo.txt","r",encoding="utf-8") as f:
#    lines = f.readlines()
#    print(lines)
#
# with open("demo.txt","r",encoding="utf-8") as f:
#    for line in f:
#        line_t=line.strip()
#        print(line_t)
# import json
# with open("orders.json","r",encoding="utf-8") as f:
#     data = json.load(f)
#     orders = data["orders"]
#     # json.loads(orders[0])
#     json.load("orders.json")
#     # print(type(data))
#     # print(data.keys())
#     # print(type(orders))
#     # print(len(orders))
#     # print(json.dumps(orders[0],ensure_ascii=False))
#     # for o in orders:
#     #     if o["status"] == "已支付":
#     #         with open("paid.json", "w", encoding="utf-8") as f:
#     #             data2 = json.dumps(o, ensure_ascii=False, indent=2)
#     #         print(data2)
import json

# order = {"order_id": "A001", "amount": 120}
# print(type(order))      # 第 1 行输出
#
# text = json.dumps(order)
# print(type(text))       # 第 2 行输出
# print(text)             # 第 3 行输出
# # print(text["amount"])
# back =json.loads(text)
# # print(type(back),back["amount"])
# with open("orders.json","r",encoding="utf-8") as f:
#     data =json.load(f)
#
# print(type(data))
# print(data.keys())
# with open("orders.json", "r", encoding="utf-8") as f:
#     print(f)
#     print(f.read())
# paid = [{"order_id": "A003", "amount": 80}]
#
# with open("paid_test.json", "w", encoding="utf-8") as f:
#     json.dump(paid, f, ensure_ascii=False, indent=2)
#
# with open("paid_test.json", "r", encoding="utf-8") as f:
#     # print(json.load(f))
#     print(f.read())
# with open("orders.json", "r", encoding="utf-8") as f:
#     data = json.load(f)
#     print(type(data))
#
# with open("order.json","r",encoding="utf-8") as f:
#     txt =f.read()
# data = json.loads(txt)
#
# paid = [{"order_id": "A003", "amount": 80}]
#
# with open("paid.json","w",encoding="utf-8") as f:
#     json.dump(paid,f,ensure_ascii=False,indent=2)
#
# with open("demo.txt","r",encoding="utf-8") as f:
#     for i,line in enumerate(f,1):
#         print(i,line.strip())
try:
    with open("not_exist.json","r",encoding="utf-8") as f:
        data =json.load(f)
except FileNotFoundError:
    print("文件不存在")
print("程序继续执行")

try:
    with open("orders.json","r",encoding="utf-8") as f:
        data = json.load(f)
        data["orders"][0]["discount"]
except KeyError:
    print("这个键不存在")

try:
    json.load("{坏的")
except json.JSONDecodeError:
    print("JSON格式错误")