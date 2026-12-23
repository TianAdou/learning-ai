# day02/02_L2_fix.py
# 运行方式（必须在 Learning-AI 根目录下执行）：
#   cd D:\PythonProject\Learning-AI
#   .venv\Scripts\python.exe day02\02_L2_fix.py
#
# 这个文件有 3 处错。修好它们，让程序能正常打印出 5 个订单号。
# 每处错误下面写清：错在哪一行、报错原文是什么、为什么错、怎么改的。
# 注意：3 处错是有先后顺序的，前一处没修好后一处跑不到。

import json

# ---- 错误 1 ----
with open("orders.json", "r",encoding="utf-8") as f:
    data = json.load(f)
# 错在哪：
# 错在with open("orders.json", "r") as f:
# 报错原文：UnicodeDecodeError: 'gbk' codec can't decode byte 0x98 in position 96: illegal multibyte sequence
# 没有定义解码方式，导致无法正确解码 JSON 数据 Windows 默认用 GBK 解码 UTF-8 文件，遇到中文报 UnicodeDecodeError
#加上encoding="utf-8"



# ---- 错误 2 ----
with open("orders.json", "r", encoding="utf-8") as f:
    data2 = json.load(f)
# 错在哪：
# 错在data2 = json.loads(f)
# 报错原文：TypeError: the JSON object must be str, bytes or bytearray, not TextIOWrapper
# json.loads() 函数用于将 JSON 字符串解析为 Python 对象，而 f 是一个文件对象，不是 JSON 字符串。
# 改正：data2 = json.load(f)


# ---- 错误 3 ----
orders = data["orders"]
for o in orders:
    print(o["order_id"])
# 错在哪：
# 错在orders = data["order"]
# 报错原文：KeyError: 'order'
# data 中没有 "order" 这个键
# 改正：orders = data["orders"]



# ---- 附加题 ----
# 下面这段代码执行完后，屏幕上会打印什么？程序会在这里终止吗？为什么？
# try:
#     print({"a": 1}["b"])
# except KeyError:
#     print("键不存在")
# print("后面这行会不会执行？")
#
# 答：
# 答：屏幕上会打印：键不存在，后面这个会不会执行，程序不会在这里终止，try 中抛出KeyError 程序会执行except后面的代码，不影响整体代码的运行
