# 抽考题库

**规则**：每条知识点入库 1–2 张卡。**只收三类中的前两类**：概念、代码模式；API 参数不入库（只练查文档）。

**抽题**：每天开课抽「已学过 且 到期日 ≤ 今天」的卡 3 张（随机打乱顺序），闭卷回答，答不出当场补。**到期卡 0 张就跳过抽考直接开课**（D1 首日即为此情况）。

**艾宾浩斯到期日**：入库日 + 1 天 / + 2 天 / + 4 天 / + 7 天 / + 15 天（答错则重置为次日）。

| 编号 | 知识点 | 问题（正面） | 答案（背面） | 入库日 | 下次到期 | 上次结果 |
|---|---|---|---|---|---|---|
| K001 | 字典 items() | `d.items()` 返回什么？在 for 里怎么写？ | 返回 (键, 值) 成对序列；`for k, v in d.items()` | 12-22 收尾 | 12-25 | ✓ 12-23（未说出「成对序列」） |
| K002 | 字典推导式 | 把 `{"a":1,"b":2}` 每个值乘 10，一行写 | `{k: v*10 for k, v in d.items()}` | 12-22 收尾 | 12-23 | 待考 |
| K003 | 取值 [] vs get | `d["x"]` 和 `d.get("x")` 键不存在时分别怎样？ | `[]` 抛 KeyError 终止程序；`.get()` 返回 None，可传第二参数当默认值 | 12-22 收尾 | 12-23 | 待考 |
| K004 | 遍历拿到什么 | `for x in d:` 里的 x 是什么？要键值对怎么写？ | x 是键不是值；`for k, v in d.items()` | 12-22 收尾 | 12-23 | 待考 |
| K005 | 推导式结构 | 字典推导式三段结构？和列表推导式的差别？ | `{键: 值 for 变量 in 可迭代对象 if 条件}`；必须写「键: 值」带冒号两半 | 12-22 收尾 | 12-23 | 待考 |
| K006 | 嵌套取值 | orders 是列表套字典，取第一条的 amount 怎么写？ | `orders[0]["amount"]` 先下标再键 | 12-22 收尾 | 12-23 | 待考 |
| K007 | 计数模式 | 统计每个元素出现次数的核心一行？ | `count[s] = count.get(s, 0) + 1` | 12-22 收尾 | 12-25 | ✓ 12-23 |
| K008 | setdefault | `setdefault(k, [])` 存在/不存在返回什么？为何能接 .append()？ | 存在返回原值不覆盖；不存在插入默认值并返回；返回的是字典里那个列表的引用 | 12-22 收尾 | 12-23 | 待考 |
| K009 | 报错类型 | c 为空时 `c.get("x") + 1` 和 `c["x"] + 1` 各报什么？ | 前者 TypeError（None+1）；后者 KeyError（键不存在） | 12-22 收尾 | 12-25 | ✓ 12-23 |
| K010 | += 先读后写 | `count[s] += 1` 为什么第一次遇到 s 会报错？ | 等价 `count[s] = count[s] + 1`，先读不存在的键 → KeyError；给不存在的键赋值合法 | 12-22 收尾 | 12-23 | 待考 |
| K011 | open 模式 | `"r"` `"w"` `"a"` 各是什么？ | r 读；w 写（清空重写）；a 追加 | 12-23 收尾 | 12-24 | 未抽 |
| K012 | encoding | Windows 不写 encoding 读 UTF-8 中文文件会怎样？ | 默认 GBK 解码 → UnicodeDecodeError 或乱码；读写都写 encoding="utf-8" | 12-23 收尾 | 12-27 | ✓ 12-25（重考） |
| K013 | 三种读法 | `read()` / `readlines()` / `for line in f` 各得到什么？ | 整个字符串 / 列表（每行带 \n）/ 逐行遍历；strip() 去换行 | 12-23 收尾 | 12-24 | 未抽 |
| K014 | with 作用 | 为什么用 `with open(...) as f`？ | 块结束自动关闭（含异常），防资源泄漏、防缓冲没落盘 | 12-23 收尾 | 12-24 | 未抽 |
| K015 | JSON 四函数 | load / loads / dump / dumps 各作用于什么？ | loads 字符串→对象；dumps 对象→字符串；load 文件→对象；dump 对象→文件；带 s 操作字符串 | 12-23 收尾 | 12-26 | ✓ 12-24 |
| K016 | 两步读法 | 不用 `json.load(f)` 的两步写法？ | `text = f.read()` 然后 `data = json.loads(text)` | 12-23 收尾 | 12-24 | 未抽 |
| K017 | dump 参数 | 中文写文件要加什么参数？ | `ensure_ascii=False`（否则 \uXXXX）；`indent=2` 美化 | 12-23 收尾 | 12-24 | 未抽 |
| K018 | try/except 流程 | try 里出错后程序怎么走？ | 跳到匹配的 except → 执行 → 继续 try/except 之后的代码；**try 内出错行之后的代码不执行** | 12-23 收尾 | 12-27 | ✓ 12-25（重考，核心对，漏「except 后继续执行后续代码」） |
| K019 | 异常类型 | FileNotFoundError / json.JSONDecodeError / KeyError 各自什么时候出现？ | 文件不存在 / 内容不是合法 JSON / 字典没这个键 | 12-23 收尾 | 12-24 | 未抽 |
| K020 | 捕获不匹配 | `except FileNotFoundError` 却发生了 KeyError 会怎样？ | 未被捕获 → 程序照样终止 | 12-23 收尾 | 12-24 | 未抽 |
| K021 | 默认参数规则 | `def f(a=1, b)` 会怎样？为什么？ | 定义即 SyntaxError（3.12: parameter without a default follows parameter with a default）；位置实参从左到右绑定，必填在前可选在后 | 12-24 收尾 | 12-25 | 待考 |
| K022 | 默认参数陷阱 | `def add(x, box=[])` 连续调两次输出什么？为什么？ | `[1]` 然后 `[1, 2]`；默认值只在 def 执行时创建一次，所有调用共用同一个列表 | 12-24 收尾 | 12-25 | 待考 |
| K023 | 可变默认值安全写法 | 默认值是 list/dict 时怎么写？ | 默认写 `None`，函数内 `if box is None: box = []`（每次调用新建） | 12-24 收尾 | 12-25 | 待考 |
| K024 | *args | `*args` 接收什么？装成什么类型？ | 任意多个位置参数，装成元组（没有 append） | 12-24 收尾 | 12-25 | 待考 |
| K025 | **kwargs | `**kwargs` 接收什么？装成什么类型？ | 任意多个关键字参数，装成字典 | 12-24 收尾 | 12-25 | 待考 |
| K026 | 参数顺序 | 普通参数、*args、**kwargs 的顺序？ | 普通 → *args → **kwargs；位置实参进 args，名字=值进 kwargs | 12-24 收尾 | 12-25 | 待考 |
| K027 | 返回多值本质 | `return a, b` 返回的是什么？ | 一个元组；调用方 `x, y = f()` 解包 | 12-24 收尾 | 12-25 | 待考 |
| K028 | 解包不匹配 | `x, y, z = f()`（f 返回 2 个值）报什么？ | `ValueError: not enough values to unpack (expected 3, got 2)` | 12-24 收尾 | 12-25 | 待考 |
| K029 | UnboundLocalError | 函数内 `counter = counter + 1` 不写 global 为什么报错？ | 函数内有赋值 → Python 认定它是局部变量，执行时局部变量还没赋值 | 12-24 收尾 | 12-26 | ✗ 12-25（原因对，报错名答成 NameError，应为 UnboundLocalError） |
| K030 | global | 函数内怎么改全局变量？更推荐的替代写法？ | 函数内写 `global 变量名`；更推荐参数传入 + 返回值 | 12-24 收尾 | 12-25 | 待考 |
| K031 | class 与实例化 | 定义类并创建一个实例的两行代码？ | `class Ticket: ...` + `t = Ticket()`；类是模板，实例是造出来的对象 | 12-26 收尾 | 12-27 | 待考 |
| K032 | __init__ | 创建实例时 `__init__` 什么时候被调用？参数怎么传？ | 实例化时自动调用；`Ticket("T001")` 把 `"T001"` 传给 `__init__(self, ...)` | 12-26 收尾 | 12-27 | 待考 |
| K033 | self | 实例方法的 `self` 是什么？为什么调用时不用手传？ | 指向调用它的那个实例；`t.f()` 自动等价 `Cls.f(t)`，手传 `t.f(t)` 报 TypeError | 12-26 收尾 | 12-27 | 待考 |
| K034 | 属性查找 | `t.x` 实例属性和类属性都有时读哪个？ | 先实例自己的，没有才找类属性 | 12-26 收尾 | 12-27 | 待考 |
| K035 | 可变类属性陷阱 | 类属性是 list，`t1.tags.append("x")` 后 `t2.tags` 是什么？为什么？ | 也是 `['x']`；共享同一个列表，append 是修改不是赋值 | 12-26 收尾 | 12-27 | 待考 |
| K036 | 实例属性赋值 | `t.x = 5` 会改到类属性吗？ | 不会，在实例上新建/改自己的属性；改类属性要 `Cls.x = 5` | 12-26 收尾 | 12-27 | 待考 |
| K037 | __str__ vs __repr__ | 各在什么场景被调用？ | `print(t)` / `str(t)` 调 `__str__`；交互式直接敲对象、容器里显示调 `__repr__` | 12-26 收尾 | 12-27 | 待考 |
| K038 | 默认 print 对象 | 没定义 `__str__` 时 `print(t)` 输出什么？ | `<__main__.Ticket object at 0x...>`，无意义的地址 | 12-26 收尾 | 12-27 | 待考 |
| K039 | 为什么用类 | 同样的工单统计，类版比函数版好在哪？ | 数据存 `self.tickets` 与操作绑定，不用每次传数据；多数据集各建实例互不干扰 | 12-26 收尾 | 12-27 | 待考 |
| K040 | 常见 TypeError | `Ticket()` 但 `__init__(self, tickets)` 有必填参数，报什么？ | `TypeError: Ticket.__init__() missing 1 required positional argument: 'tickets'` | 12-26 收尾 | 12-27 | 待考 |
| K041 | 注解是否校验 | `x: int = "abc"` 能跑吗？为什么？ | 能跑；注解只是标签，Python 运行时不校验，只给 IDE/mypy 看 | 12-28 收尾 | 12-30 | 待考 |
| K042 | 容器 / 可选注解 | `dict[str, list[int]]` 什么意思？"返回 None 或字符串列表"怎么注解？ | 键 str、值 list[int]；`list[str] | None` | 12-28 收尾 | 12-30 | 待考 |
| K043 | typing 旧写法 | `List[int]` / `Optional[str]` / `Union[int, str]` 的新写法？ | `list[int]` / `str | None` / `int | str` | 12-28 收尾 | 12-30 | 待考 |
| K044 | mypy | mypy 是什么？怎么跑？ | 静态类型检查器，不运行代码只按注解报错；`python -m mypy 文件.py`；常见 arg-type / assignment | 12-28 收尾 | 12-30 | 待考 |
| K045 | dataclass 生成 | `@dataclass` 自动生成哪三个方法？哪个不生成？ | `__init__` / `__repr__` / `__eq__`；`__str__` 不生成 | 12-28 收尾 | 12-30 | 待考 |
| K046 | dataclass 可变默认值 | dataclass 字段默认值是 list 怎么写？直接 `= []` 会怎样？ | `field(default_factory=list)`；`= []` 类定义时 ValueError: mutable default ... not allowed | 12-28 收尾 | 12-30 | 待考 |
| K047 | dataclass 字段顺序 | 字段顺序规则？违反了报什么？ | 无默认值必须在前；`TypeError: non-default argument ... follows default argument` | 12-28 收尾 | 12-30 | 待考 |
| K048 | 对象属性 vs dict 下标 | `t.status` 和 `t["status"]` 什么时候用哪个？用错报什么？ | 类/dataclass 实例用 `.`；dict 用 `[]`；对象用 `[]` 报 TypeError: 'Ticket' object is not subscriptable | 12-28 收尾 | 12-30 | 待考 |
| K049 | asdict | `asdict(report)` 干什么用？不调用直接 json.dump 会怎样？ | 把 dataclass 转 dict 才能 dump；不转报 TypeError: Object of type Report is not JSON serializable | 12-28 收尾 | 12-30 | 待考 |
| K050 | dataclass 常见报错 | 类里只有注解、忘写 `@dataclass` 和 `__init__`，`Ticket("T001","app")` 报什么？ | `TypeError: Ticket() takes no arguments` | 12-28 收尾 | 12-30 | 待考 |
| K051 | 闭包 | 闭包是什么？内层函数改外层变量要写什么？不写报什么？ | 内层函数 + 记住的外层变量；改外层变量写 `nonlocal x`；不写 `UnboundLocalError` | 12-29 收尾 | 12-31 | 待考 |
| K052 | 装饰器本质 | `@deco` 等价于哪行？`f = deco(f)` 时 wrapper 的函数体执行了吗？ | `f = deco(f)`；没有，装饰时只创建 wrapper 对象，函数体等 `f()` 时才跑 | 12-29 收尾 | 12-31 | 待考 |
| K053 | 装饰器缺 return | 装饰器里少写 `return wrapper`，什么时候报什么？ | 装饰时不报，调用时 `TypeError: 'NoneType' object is not callable` | 12-29 收尾 | 12-31 | 待考 |
| K054 | wrapper 参数 | 为什么 wrapper 固定写 `(*args, **kwargs)`？不写装饰带参函数报什么？ | 收任意位置/关键字参数并原样转发；不写报 `TypeError: wrapper() takes 0 positional arguments but 1 was given` | 12-29 收尾 | 12-31 | 待考 |
| K055 | functools.wraps | `wraps` 干什么？不写 `f.__name__` / `f.__doc__` 是什么？ | 复制元信息并挂 `__wrapped__`；不写 `__name__` 为 `wrapper`、`__doc__` 为 None | 12-29 收尾 | 12-31 | 待考 |
| K056 | 带参装饰器 | `@repeat(3)` 三层分别收什么返什么？等价于哪行？ | `repeat(times)` 收数字返 decorator；`decorator(func)` 收函数返 wrapper；`wrapper(*a,**kw)` 收调用参数；等价 `hi = repeat(3)(hi)` | 12-29 收尾 | 12-31 | 待考 |
| K057 | 装饰器叠加顺序 | `@a @b` 叠在 `def f` 上谁最外？等价写法？ | b 先套、a 最外；等价 `f = a(b(f))` | 12-29 收尾 | 12-31 | 待考 |
| K058 | 异常路径 timer | 计时装饰器 `print` 在 `func()` 后，被装饰函数抛异常时打印吗？ | 不打印，异常中断；要打印用 `try/finally` | 12-29 收尾 | 12-31 | 待考 |
| K059 | wrapper.count | 计数器为什么写 `wrapper.count += 1` 且不用 `nonlocal`？初始值放哪？ | 改属性不是重绑名字；`wrapper.count = 0` 放在 `def wrapper` 外、`return wrapper` 前只做一次 | 12-29 收尾 | 12-31 | 待考 |
| K060 | 括号混用 | `target.get['status']` 报什么？为什么？ | `TypeError: 'builtin_function_or_method' object is not subscriptable`；方法调用用 `()`，`[]` 是下标 | 12-29 收尾 | 12-31 | 待考 |
| K061 | 协程对象 | `async def foo(): return 1` 后写 `coro = foo()`，函数体执行了吗？`coro` 是什么？ | 没执行；返回 coroutine 对象，必须 `await` 或 `asyncio.run` 驱动；不驱动会出 never awaited 警告 | 12-30 收尾 | 01-01 | 待考 |
| K062 | asyncio.run 位置 | `asyncio.run` 能写在 `async def main()` 里吗？为什么？ | 不能，协程内已有事件循环，再 run 报 `RuntimeError: asyncio.run() cannot be called from a running event loop`；协程内只能 `await` | 12-30 收尾 | 01-01 | 待考 |
| K063 | await 与 sleep | `await` 干了什么？`asyncio.sleep` 和 `time.sleep` 区别？ | 交出控制权挂起当前协程让循环跑别的、到点恢复；`asyncio.sleep` 让出循环非阻塞，`time.sleep` 阻塞整个事件循环 | 12-30 收尾 | 01-01 | 待考 |
| K064 | gather 顺序与异常 | `gather` 结果顺序按什么排？某任务抛异常默认怎样？ | 按传入顺序返回列表；默认 `return_exceptions=False` 第一个异常直接向上抛，其余不取消但结果拿不到 | 12-30 收尾 | 01-01 | 待考 |
| K065 | return_exceptions 统计 | `return_exceptions=True` 时异常长什么样？怎么统计成功几个？ | 异常对象作为值放在列表对应位置；`sum(1 for r in results if not isinstance(r, Exception))` | 12-30 收尾 | 01-01 | 待考 |
| K066 | create_task | `asyncio.create_task(coro)` 和直接 `await coro` 区别？任务何时开始跑？ | `await` 串行等它跑完；`create_task` 立即排进循环并发调度、返回 Task 可 `await t` 取结果 | 12-30 收尾 | 01-01 | 待考 |
| K067 | wait_for 超时 | `asyncio.wait_for(coro, timeout=0.5)` 超时干什么？抛什么？想返回“超时”怎么办？ | 取消内部协程并抛 `asyncio.TimeoutError`；`try/except asyncio.TimeoutError` 返回兜底值 | 12-30 收尾 | 01-01 | 待考 |
| K068 | to_thread | 同步阻塞函数要在协程里跑怎么写？为什么不能直接调？ | `await asyncio.to_thread(fn, *args)`（传函数本身和参数）；直接调会阻塞事件循环，写成 `fn(...)` 还会先执行/传错对象 | 12-30 收尾 | 01-01 | 待考 |
| K069 | 星号解包 | `gather(*(safe_check(t) for t in tickets))` 里的 `*` 做什么？`gather` 收几个参数？ | `*` 把生成器/列表摊成多个位置参数；`gather` 收 `*aws` 多个位置参数，结果按顺序返回 | 12-30 收尾 | 01-01 | 待考 |
| K070 | 循环变量赋值 | `for item in result: if ...: item = {...}` 为什么改不到列表？正确写法？ | 给循环变量重新赋值只是改局部指向；用 `for i, item in enumerate(result): result[i] = {...}` 按索引改 | 12-30 收尾 | 01-01 | 待考 |

> 注：D1 开课时无到期卡，跳过抽考；K001–K010 于 12-23 抽考 3 张（K001/K007/K009 全对，推到 12-25）；K011–K020 于 12-23 收尾入库，12-24 到期。
