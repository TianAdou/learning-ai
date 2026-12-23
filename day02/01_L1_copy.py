# day02/01_L1_copy.py
# 运行方式（必须在 Learning-AI 根目录下执行）：
#   cd D:\PythonProject\Learning-AI
#   .venv\Scripts\python.exe day02\01_L1_copy.py

import json

# ========== 1. 写文本文件 ==========
# "w" = 写入（覆盖原有内容）；encoding="utf-8" 必须写，否则 Windows 默认用 GBK，中文会乱码
with open("day02/hello.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

# ========== 2. 读文本文件 ==========
# with 结束时会自动关闭文件，不用手动 f.close()
with open("day02/hello.txt", "r", encoding="utf-8") as f:
    text = f.read()          # 一次读完整个文件 -> 一个字符串
print(text)

with open("day02/hello.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()    # 读成列表，每行带结尾的 \n
print(lines)

with open("day02/hello.txt", "r", encoding="utf-8") as f:
    for line in f:           # 逐行遍历
        print(line.strip())  # strip() 去掉结尾的 \n

# ========== 3. json.dumps / json.loads：字符串 <-> Python 对象 ==========
order = {"order_id": "A001", "status": "已支付", "amount": 120}

text = json.dumps(order)                     # dict -> JSON 字符串
print(text)                                  # 中文默认被转成 \uXXXX 转义
print(json.dumps(order, ensure_ascii=False)) # 加 ensure_ascii=False 才保留中文

back = json.loads(text)                      # JSON 字符串 -> dict
print(back["amount"])                        # 120

# ========== 4. json.dump / json.load：文件 <-> Python 对象 ==========
with open("day02/order.json", "w", encoding="utf-8") as f:
    json.dump(order, f, ensure_ascii=False, indent=2)   # dict 直接写进文件

with open("day02/order.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                               # 文件直接读成 dict
print(loaded)

# ========== 5. 综合：读 orders.json 并统计 ==========
with open("day02/orders.json", "r", encoding="utf-8") as f:
    data = json.load(f)          # data 是一个 dict：{"updated_at": ..., "orders": [...]}

orders = data["orders"]          # 取出里面的列表
print("订单总数:", len(orders))

count = {}
total = 0
for o in orders:
    s = o["status"]
    count[s] = count.get(s, 0) + 1   # D1 的计数，这里数据来自文件
    total += o["amount"]
print(count)
print("总金额:", total)

# ========== 6. try / except：出错不让程序崩 ==========
# 情况 1：文件不存在
try:
    with open("day02/not_exist.json", "r", encoding="utf-8") as f:
        json.load(f)
except FileNotFoundError:
    print("文件不存在，已跳过")

# 情况 2：文件存在但内容不是合法 JSON
try:
    json.loads("{不是合法的json")
except json.JSONDecodeError:
    print("JSON 格式错误")

# 情况 3：字典里没有这个键
try:
    print(orders[0]["discount"])
except KeyError:
    print("字段缺失：discount")

print("程序没有崩，继续往下执行")
