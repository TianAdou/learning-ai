# 错题本 / 报错本

规则：卡住或写错时记一条。不记「我不会」，记清楚「我错在哪一步」。
格式：日期 | 文件行号 | 报错原文（最后一行）| 我的猜测 | 真实原因 | 修法 | 下次怎么避免

---

## 2026-12-22 | day01/00_scratch.py 第 9 行
- 报错原文：`KeyError: 'gender'`
- 我的猜测：以为键名写错了
- 真实原因：student 里没有 `"gender"` 这个键；`[]` 读不存在的键直接抛 KeyError，程序在这行终止，后面的代码全部不执行
- 修法：`student.get("gender")`（返回 None）或 `student.get("gender", "未知")` 给默认值
- 下次怎么避免：「确定有」用 `[]`，「可能有」一律 `.get()`

## 2026-12-22 | day01/00_scratch.py 第 68 行
- 报错原文：`TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`
- 我的猜测：以为是 KeyError
- 真实原因：`c.get("红")` 键不存在时返回 None（不报错），`None + 1` 才抛 TypeError
- 修法：`c.get("红", 0) + 1`，给不存在的键一个默认值 0
- 下次怎么避免：分清两种错——`c["红"]` 报 KeyError；`c.get("红") + 1` 报 TypeError

## 2026-12-22 | day01/02_L2_fix.py 第 11 行
- 报错原文：`NameError: name 'name' is not defined`
- 我的猜测：以为键写法有格式问题
- 真实原因：`user[name]` 里 name 没加引号，Python 把它当变量名去找，找不到这个变量
- 修法：`user["name"]`，键是字符串就必须带引号
- 下次怎么避免：方括号里不是数字，就必须是带引号的字符串

## 2026-12-22 | day01/02_L2_fix.py 第 15 行
- 报错原文：`ValueError: too many values to unpack (expected 2)`
- 我的猜测：知道 for 写法不对，但不知道错在哪
- 真实原因：字典直接遍历拿到的是键（字符串 "name"/"age"），`for k, v` 要把一个字符串拆成两个变量，长度对不上
- 修法：`for k, v in user.items()`
- 下次怎么避免：遍历字典拿键值对，永远写 `.items()`

## 2026-12-22 | day01/02_L2_fix.py 第 21 行
- 报错原文：`TypeError: '>=' not supported between instances of 'str' and 'int'`
- 我的猜测：以为也是 ValueError（跟上一题一样）
- 真实原因：少了 `.items()`，"语文"刚好 2 个字被拆成 k="语"、v="文"，`v >= 90` 变成字符串和整数比大小
- 修法：`{k: v for k, v in scores.items() if v >= 90}`
- 下次怎么避免：同一个根因（缺 `.items()`）报错可能不同，一定先看报错原文再下结论
