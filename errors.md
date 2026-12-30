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

## 2026-12-26 | day02/tickets.json 第 10 行
- 报错原文：`json.JSONDecodeError`（被 `except json.JSONDecodeError` 捕获，脚本打印 `数据文件损坏: ...`）
- 我的猜测：以为数据文件没问题，是脚本路径读不到
- 真实原因：编辑时把 `W1_weekly.py` 底部「报告结构」注释块误贴进了 `tickets.json`（第 10–26 行）；JSON 不支持 `#` 注释，`json.load` 解析失败
- 修法：删掉 `tickets.json` 第 10 行及之后的内容，只保留 7 条工单的 `[...]`
- 下次怎么避免：改完数据文件先单独 `json.load` 验证；粘贴前看清目标文件

## 2026-12-26 | tests/weekly/W1_weekly.py 第 87 行
- 报错原文：不报错，但 `reports/ticket_report.json` 里 `by_channel` 只有一条 `"null": 7`
- 我的猜测：以为 `.get()` 里放字段值也能取到
- 真实原因：`t.get(t["channel"])` 先取出值 `"app"`，再拿 `"app"` 当 key 去工单里找字段 → 返回 `None`；所有工单落到 `None` 这个键，JSON 序列化后变成 `"null"`
- 修法：`ch = t.get("channel")` 或 `ch = t["channel"]`
- 下次怎么避免：`.get()` 括号里永远是字段名字符串，不要嵌套取值

## 2026-12-26 | tests/weekly/W1_weekly.py 第 82-83 行
- 报错原文：不报错，但 JSON 里 `"open": [4]`、`"closed": [2]`（列表不是数字）
- 我的猜测：以为赋值行末逗号可有可无
- 真实原因：`report["open"] = len(...),` 末尾逗号让右边变成单元素元组 `(4,)`
- 修法：删掉赋值语句末尾的逗号
- 下次怎么避免：赋值行尾出现逗号就是元组；写完打印一下值或类型

## 2026-12-29 | day06/04_business.py 第 96 行
- 报错原文：`TypeError: 'builtin_function_or_method' object is not subscriptable`
- 我的猜测：以为 `.get` 也能用方括号取值
- 真实原因：把方法调用写成了下标 `target.get['status',"unknown"]`；`[]` 是下标，`()` 才是调用方法或函数
- 修法：`target.get("status", "unknown")`
- 下次怎么避免：先看后缀——`.get` 是方法，永远跟圆括号；方括号只出现在 `字典[键]`、`列表[下标]`

## 2026-12-29 | day06/03_L3_homework.py 第 69-75 行
- 报错原文：不报错，但 `hi()` 不打印 `hi`、`hi.count` 恒为 1
- 我的猜测：以为 `wrapper.count = 0` 放函数体里也能初始化
- 真实原因：`wrapper.count = 0` 写进了 wrapper 函数体，每次调用都清零；且只 `return wrapper.count` 没调用原函数 `func(*args, **kwargs)`
- 修法：初始化挪到 `def wrapper` 外、`return wrapper` 前；函数体里 `wrapper.count += 1` 后 `return func(*args, **kwargs)`
- 下次怎么避免：初始化（只做一次）写在代码外面，每次调用要做的写里面；装饰器 wrapper 永远要调原函数并返回结果

## 2026-12-29 | day06/01_L1_mine.py 第 94 行
- 报错原文：不报错，但结果为 `1999999000000`（应为 `19999900000`），耗时也慢约 10 倍
- 我的猜测：跟打时数字凭印象敲
- 真实原因：`slow_sum(2000000)` 多敲了一个 0
- 修法：改回 `slow_sum(200000)`
- 下次怎么避免：跟打时数字和输出要逐位比对，结果差 10 倍/100 倍先查参数而不是怀疑逻辑

## 2026-12-30 | day07/04_business.py 第 118 行
- 报错原文：`RuntimeError: asyncio.run() cannot be called from a running event loop`
- 我的猜测：以为 `main` 里也要再用 `asyncio.run` 才能跑 `run_all`
- 真实原因：`main` 是 `async def`，已经被文件最外层的 `asyncio.run(main())` 放进事件循环；在协程里再调 `asyncio.run` 就是套娃，事件循环不允许
- 修法：`result = await run_all(tickets)`；`asyncio.run` 只保留 `__main__` 那一处
- 下次怎么避免：协程内部启动另一个协程只能 `await` 或 `create_task`；写完看全文件 `asyncio.run` 是不是只出现一次

## 2026-12-30 | day07/04_business.py 第 73-82 行
- 报错原文：未报错，但 `DATA` 指向不存在的文件时会直接崩（`FileNotFoundError` 没被接住）
- 我的猜测：以为 `try` 写在 `with open` 里面就能抓到文件不存在的异常
- 真实原因：`open(path)` 在进入 `with` 之前就执行了，异常发生在 `try` 之外；`try` 必须包住 `open` 那一句
- 修法：`try:` 放最外层，`with open(...) as f:` 整段放进 `try`
- 下次怎么避免：`try` 要包住“会抛异常的那一句”，不是它里面/后面的语句；写完用不存在路径测一次

## 2026-12-30 | day07/04_business.py 第 105-107 行
- 报错原文：未报错，但 `run_all` 里把异常项替换成新 dict 没生效
- 我的猜测：以为 `for item in result:` 里 `item = {...}` 能改列表里的元素
- 真实原因：`item` 只是循环变量（指向某元素的局部名字），重新赋值只是让它改指向新 dict，列表里那一格没动
- 修法：`for i, item in enumerate(result):` 后写 `result[i] = {...}`
- 下次怎么避免：循环里要改容器元素 → 用下标改，别给循环变量赋值

## 2026-12-30 | day07/04_business.py 第 86 行
- 报错原文：未报错，但 T007 不超时，汇总变成 `成功 7 | 超时 0`
- 我的猜测：凭印象写了 `"007"`，没对照数据
- 真实原因：`tickets.json` 里工单号是 `"T007"`，`ticket.get("ticket_id") == "007"` 永远为 False
- 修法：用顶部常量 `SLOW_ID`（`"T007"`）对比；0.6/0.2/0.5 也统一用常量
- 下次怎么避免：字符串常量别手写，用文件顶部定义好的；阈值/ID 对齐先打印数据对一眼

## 2026-12-30 | 板块 2 自测（gather 未 await）
- 报错原文：`RuntimeWarning: coroutine 'gather' was never awaited`；`print(results)` 打印 `<coroutine object gather at 0x...>`，耗时 0.00s
- 我的猜测：以为 `asyncio.gather(...)` 直接就能拿到结果列表
- 真实原因：`gather(...)` 返回的也是协程对象，前面没 `await` 就没人驱动它执行，两个 `fetch` 一行都没跑
- 修法：`results = await asyncio.gather(...)`；顶层 `asyncio.run(main())`
- 下次怎么避免：任何 async def 调用/gather/create_task 的返回值，先看前面有没有 `await`；打印出 `<coroutine object ...>` 就是没驱动

## 2026-12-30 | 板块 4 自测（to_thread 传参）
- 报错原文：不报错，但 `asyncio.to_thread(sync_job())` 把协程对象传进了线程，耗时不对
- 我的猜测：以为 to_thread 里要把函数调用了传进去
- 真实原因：`sync_job()` 返回的是协程对象，不是函数；`to_thread` 第一个参数要传**函数本身**，参数跟在后面
- 修法：`await asyncio.to_thread(time.sleep, 0.3)`；async 函数不需要线程，直接 `await asyncio.sleep(0.3)`
- 下次怎么避免：`to_thread(函数, 参数1, 参数2)` 不带第一对括号；只有同步阻塞函数（time.sleep、requests）才放进 to_thread
