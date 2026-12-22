# ============================================================
# Day 1 · L1 跟打
# 主题：字典 + 字典推导式 + 嵌套结构
# 用法：原样敲一遍（不许复制），运行，确保一行不差地跑通
# 运行：python 01_L1_copy.py
# ============================================================

# ---------- 1. 字典是什么 ----------
# 字典 = 键值对集合，用花括号 {}，格式 {键: 值}
# 键必须不可变（字符串/数字/元组），值什么都可以

student = {
    "name": "小明",
    "age": 20,
    "scores": [88, 92, 75],      # 值可以是列表
}

print(student["name"])            # 方括号 + 键 取值
print(student.get("age"))         # get：键不存在返回 None，不报错
print(student.get("gender", "未知"))   # get 第二个参数 = 默认值

# ---------- 2. 增删改 ----------
student["city"] = "上海"    # 键不存在 -> 新增
student["age"] = 21         # 键存在   -> 覆盖
del student["scores"]       # 删除
print(student)

# ---------- 3. 遍历 ----------
person = {"name": "小红", "age": 18, "city": "北京"}

for k in person:                  # 只拿键
    print(k)

for k, v in person.items():       # 同时拿键和值（最常用）
    print(f"{k} = {v}")

print(list(person.keys()))        # 所有键 -> 列表
print(list(person.values()))      # 所有值 -> 列表

# ---------- 4. 字典推导式（今天的主角） ----------
# 写法：{新键: 新值 for 变量 in 可迭代对象}
# 和列表推导一个思路，只是 [ ] 变 { }，并且要写"键:值"两段

# 4.1 把所有值乘以 10 —— 这就是入场诊断第 5 题的答案
d = {"a": 1, "b": 2}
d10 = {k: v * 10 for k, v in d.items()}
print(d10)                         # {'a': 10, 'b': 20}

# 4.2 带条件过滤：只保留 >= 90 的
scores = {"语文": 88, "数学": 95, "英语": 72, "物理": 90}
good = {k: v for k, v in scores.items() if v >= 90}
print(good)                        # {'数学': 95, '物理': 90}

# 4.3 翻转键值（key 和 value 互换）
flip = {v: k for k, v in scores.items()}
print(flip)                        # {88: '语文', 95: '数学', 72: '英语', 90: '物理'}

# ---------- 5. 嵌套结构：真实接口返回长这样 ----------
orders = [
    {"order_id": "A001", "status": "已支付", "amount": 120},
    {"order_id": "A002", "status": "已取消", "amount": 300},
    {"order_id": "A003", "status": "已支付", "amount": 80},
]
# 列表套字典 = API 返回的 JSON 解析后的样子，记住这个形状

print(orders[0]["amount"])         # 第一单的金额：120

# ---------- 6. 嵌套 + 计数（业务里极常用） ----------
count = {}
for o in orders:
    s = o["status"]
    count[s] = count.get(s, 0) + 1     # 没有这个键就从 0 开始，有就 +1
print(count)                       # {'已支付': 2, '已取消': 1}

# 顺便：过滤出已支付的订单
paid = [o for o in orders if o["status"] == "已支付"]
print(len(paid))                   # 2
