# ============================================================
# Day 1 · L2 改错
# 下面代码里有 3 处错。找出它们，修好，并在每处下面的
# "# 错在哪：___" 上写清楚错在哪一行、为什么错
# 修完运行，能打印出正确结果才算过
# ============================================================

user = {"name": "小明", "age": 20}

# ---- 错误 1 ----
print(user["name"])
# 错在哪：
#键的写法错误，name没有加""被认为是变量，报错是NameError;正确的应该是print(user["name"])
# 【补充】完整报错：NameError: name 'name' is not defined —— 这题过
# ---- 错误 2 ----
for k, v in user.items():
    print(k, v)
# 错在哪：
#for循环错误，报错是ValueError: too many values to unpack正确的应该是for k,v in user.items()
# 【补充】报错全句：ValueError: too many values to unpack (expected 2)
# 【补充】原因没写：字典直接遍历时拿到的每一项是「键」，即字符串 "name"/"age"；
#        for k,v 试图把 1 个字符串拆成 2 个变量，长度（4、3）对不上 → ValueError
# ---- 错误 3 ----
scores = {"语文": 88, "数学": 95, "英语": 72}
high = {k: v for k, v in scores.items() if v >= 90}
print(high)
# 错在哪：
#字典推导式中的for循环有问题，报错为TypeError;正确的应该是{k:v for k,v in scores.items() if v>=90}
# 【补充】报错全句：TypeError: '>=' not supported between instances of 'str' and 'int'
# 【补充】原因没写：少了 .items() → 遍历出来的是键（字符串）；
#        "语文" 刚好 2 个字，被拆成 k="语"、v="文"，于是 v >= 90 变成字符串和整数比较 → TypeError
#        （错误 2 是 ValueError、错误 3 是 TypeError，根子都在少了 .items()，但报错类型不同）
# ============================================================
# 附加题（改完上面 3 处再做）：
# 让 highscores 打印出 {'数学': 95}
# 并且验证：当字典里没有 "物理" 这个键时，
# scores.get("物理", 0) 会返回什么？
# ============================================================
highscore ={k:v for k,v in scores.items() if v>=95}
print(highscore)
print(scores.get("物理",0))