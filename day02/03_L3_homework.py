# day02/03_L3_homework.py
# 运行方式（必须在 Learning-AI 根目录下执行）：
#   cd D:\PythonProject\Learning-AI
#   .venv\Scripts\python.exe day02\03_L3_homework.py
#
# 规则：不许回头看 01_L1_copy.py；变量名要有意义；每段至少 1 行注释。
# 卡住先自己想 10 分钟，再看提示。

import json

# ============ 题 1（基础）============
# 读 day02/orders.json，打印每个订单的 order_id 和 amount，格式：
#   A001 120
#   A002 300
#   ...
# 提示：json.load(f) 得到 dict，再 data["orders"] 取列表。

# 在这里写：
with open("orders.json","r",encoding="utf-8") as f:
    data =json.load(f)
    for order in data["orders"]:
        print(order["order_id"],order["amount"])


# ============ 题 2（进阶）============
# 统计每个 status 的订单数（沿用 D1 的 count.get(s, 0) + 1），
# 并计算所有订单的总金额。把结果写成一个 dict 存到 day02/result.json：
#   {"count": {...}, "total": 总金额}
# 要求：ensure_ascii=False, indent=2
# 提示：with open(..., "w", encoding="utf-8") as f: json.dump(结果, f, ...)

# 在这里写：
total =0
count={}
for order in data["orders"]:
    total+=order["amount"]
    count[order["status"]]=count.get(order["status"],0)+1
result = {"count":count,"total":total}
with open("result.json","w",encoding="utf-8") as f:
    json.dump(result,f,ensure_ascii=False,indent=2)


# ============ 题 3（挑战）============
# 写一个函数 safe_load(path)，返回列表：
#   - 文件存在且是合法 JSON -> 返回解析后的内容
#   - 文件不存在 -> 打印一句提示，返回 []
#   - 文件内容不是合法 JSON -> 打印一句提示，返回 []
# 然后用它读三个文件并打印返回值：
#   safe_load("day02/orders.json")      # 这个文件是 dict，不是列表，返回原样即可
#   safe_load("day02/not_exist.json")   # -> []
#   safe_load("day02/broken.json")      # -> []（这个文件内容坏掉了，你自己建一个写点非法内容）
# 提示：try / except FileNotFoundError / except json.JSONDecodeError

# 在这里写：
def safe_load(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("文件不存在")
        return []
    except json.JSONDecodeError:
        print("文件内容不是合法 JSON")
        return []
print(safe_load("orders.json"))
print(safe_load("not_exist.json"))
print(safe_load("broken.json"))
