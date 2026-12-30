# 学习进度台账

每天一小节：板块判定（①②③④ 过/挂）+ 抽考结果 + 当日偏差。
规则：判定结果当天写这里，只在对话里说过的算没发生。

## 2026-12-22（D1）
- 板块1 字典基础：**过**（讲 ✓ / 写 ✓ / 改错 ✓ / 迁 待业务验证）— 14:03 判定
- 板块2 字典推导式：**过**（讲 ✓（补讲「为何要 .items()」）/ 写 ✓ / 改错 ✓ / 迁 待业务）— 14:11 判定
- 板块3 嵌套 + 计数：**过**（14:37 补测后：None / 0 / 5 输出正确；KeyError vs TypeError 已分清）
- 板块4 L1 跟打：**过**（14:48；01_L1_mine.py 输出与 01 完全一致，5 行对）
- 板块5 L2 改错：**过**（20:50 补全报错类型与原因：NameError / ValueError / TypeError 三条均到位）
- 板块6 L3 作业：**过**（21:06 核验：题1 ✓；题2 已补空格过滤，输出无空格 ✓；题3 setdefault 通用版 ✓）
- 板块7 业务变形：**过**（21:17 核验：3 个输出全对；最后一问核心答出 KeyError 与 get 默认值 0，补一句「+= 先读后写」即完整）
- 抽考：D1 无到期卡，跳过
- 收尾：笔记 [x] 简历日志 [x] 题库加卡 [x] 时间记录 [x]
- GitHub：注册 TianAdou（邮箱 tianshunyaoui@163.com，无强制 2FA）；仓库 `TianAdou/learning-ai` 已建并首次 push（main，commit 037b9bc）；用户已装 Git 2.56.1（winget）

## 2026-12-23（D2）
- 开场抽考 K001/K007/K009：**3/3 过**（到期推到 12-25）
- 板块1 文件读写：**过**（14:52 输出正确，UnicodeDecodeError 实测；补正：with 是保证自动关闭，不是「省内存」）
- 板块2 JSON：**过**（首测挂 2 项：两步读法 B、enumerate 解包；换小步重讲后 15:57 重测 3/3 过）
- 板块3 异常处理：**过**（16:07 两段输出对；改 except KeyError 的推断正确：未捕获 → 程序终止）
- 板块4 L1 跟打：**过**（16:23 输出含 总金额 695 / 已支付3 已取消2 / 程序没有崩，继续往下执行）
- 下午段结束：16:23（计划 16:45 提前 22 分钟）
- 板块5 L2 改错：**过**（17:28 3 处改对、报错原文对、附加题对；纠正：错误1 是解码失败非解析失败；措辞「抛出/捕获」）
- 板块6 L3 作业：**过**（17:48 补建 broken.json + 三次调用 + 路径统一 day02/；输出 dict / 文件不存在+[] / 文件内容不是合法 JSON+[]）
- 板块7 业务变形：**过**（17:59 两行计数输出对；report 读回对；with 回答到位）
- 收尾：笔记 [x]（助手代写 notes/2026-12-23.md）简历日志 [x] 题库加卡 [x]（K011–K020，12-24 到期）时间记录 [x]
- 时长规则（v9，12-23 晚定）：**不考核时长**，以板块判定过为准；日志只记日期 + 完成板块；快则压缩模块（先测后跳），慢则次日重讲

## 2026-12-24（D3：函数进阶）
- 开场抽考 K012/K015/K018：**1/3 过**（K015 ✓ → 推到 12-26；K012 ✗ 异常名答成不存在的 EncodingError，应为 UnicodeDecodeError → 重置 12-25；K018 ✗ 答「try 内出错行之后继续执行」，正确是「try 内出错行之后不执行，跳到 except 执行完再继续 try/except 之后」→ 重置 12-25）
- 当天先导测试（5 题，不计分）：第1题 f(2)=3/f(2,3)=5 对，但 `def f(a=1, b)` 判断错（实为定义期 SyntaxError）；第2题默认参数陷阱 ✗（答成每次新列表，实为共用）；第3题 *args/**kwargs 不会；第4题返回多值未答到点；第5题 global 不知道 → **结论：今天全部知识点按正常节奏从零讲**
- 板块1 默认参数 + 陷阱：**过**（15:28 重测 3/3：输出 [1]/[2]/[1,3] 对；原理解释对；box=None 安全写法对。首测预测错在把 add_right(2,box=[]) 结果当 [1,2]，已用 def 时 _BOX=[] 等价模型 + id() 对比重讲）
- 板块2 位置/关键字参数 + *args/**kwargs：**过**（15:50 total 输出 6/10/0；build_profile 输出正确；g(1,2,x=3,y=4) 输出 (1, 2) {'x': 3, 'y': 4}；args.append 报 AttributeError: 'tuple' object has no attribute 'append'）
- 板块3 返回多值（元组解包）：**过**（16:06 div_info 输出 3 2；count_pos_neg 自定数据 [3,-1,0,-4] 输出 1 2 正确；res 为 (3, 2) tuple；x,y,z 解包报 ValueError: not enough values to unpack (expected 3, got 2)）
- 板块4 作用域 + global：**过**（16:28 NameError / UnboundLocalError 原文对；global 版输出 5；不用 global 版输出 5；第5问关键点对。补充：不用 global 版本改为参数进返回值出更干净）
- 板块5 L1 跟打 day03/01_L1_mine.py：**过**（16:42 末尾输出与 01 一致：(1, 9) tuple / 调用前 0 调用后 2 / 我是外层 / [10, 20, 30] / [2, 3, 4]）
- 板块6 L2 改错 day03/02_L2_fix.py：**过**（16:49 三处改对：box=None / f(a=1,b=10) / global counter；附加题 stats 输出 60 20.0；运行输出 [1] [2] 11 3。规则变更：L2 以后只改代码，不写错因说明）
- 板块7 L3 作业 day03/03_L3_homework.py：**过**（17:53 运行输出全对：你好同学小明等3行 / 8 / ticket dict / 2 8 5.0 / 3；SyntaxError 原文实测为 3.12 新文案 parameter without a default follows parameter with a default 正确；sum_positive 用了生成器表达式，等价于列表推导式）
- 板块8 业务变形 day03/04_business.py：待测
- 板块8 业务变形 day03/04_business.py：**过**（18:41 六行输出全对：全部渠道计数 / open 计数 / group_ids open / group_ids 全部 / build_report 默认 / build_report 周报 with_ids；中间纠正：if 闸门与计数行分工、status 过滤写法、ticket_id 键名、build_report 参数名）
- D3 收尾（18:41）：笔记 [x]（notes/2026-12-24.md，10 题模拟问答）简历日志 [x] 题库加卡 [x]（K021–K030，12-25 到期）时间记录 [x]（time-log 记 D3 日期 + 8 板块）

## 2026-12-25（D4：类与对象 + 第一次周闭环）
- 开场抽考 K012/K018/K029：**2/3 过**（K012 ✓ UnicodeDecodeError → 推 12-27；K018 ✓ 核心对，补「except 执行完继续走 try/except 之后的代码」→ 推 12-27；K029 ✗ 原因对但报错名答成 NameError，应为 UnboundLocalError → 重置 12-26）
- 先导测试（5 题，不计分）：1 class/实例/__init__ 有感觉但表述不准（「不写也会自动执行」错），self 不会；2 输出对（A001: 120）但 self 是谁不知道；3 `1 0` 对；4 __str__ 不会；5 self 为什么不用传不会 → **结论：self、__str__、类属性/实例属性原理按正常节奏从零讲**
- 板块1 class / __init__ / self：**过**（14:39 输出全对，`t1.summary(t1)` 报 TypeError 验证了 self 自动传，self 解释正确）
- 板块2 实例属性 vs 类属性（含可变类属性陷阱）：**过**（14:58 输出 2/1/0、['A001']、99/0/0 全对；共享与赋值的区别解释正确）
- 板块3 __str__ / __repr__：**过**（15:44 四组输出/报错全对）
- 板块4 L1 跟打 day04/01_L1_mine.py：**过**（16:10 末尾 6 行输出与 01 一致）
- 板块5 L2 改错 day04/02_L2_fix.py：**过**（16:16 三处改对输出正确 + 附加题通过，格式少一个空格不影响）
- 板块6 L3 作业 day04/03_L3_homework.py：**过**（16:49 三题全对，路径统一为 day02/tickets.json，open_ids 改为无参）
- 板块7 业务变形 day04/04_business.py：**过**（12-25 下午 4 行输出全对；12-26 修路径用 `__file__` 定位项目根、补 `__str__` 空格）
- 板块8 第一次周闭环：**周测通过（12-26）**：`tests/weekly/W1_weekly.py` 工单周报生成器，验收 4/4（摘要格式 / JSON 8 字段 / 路径不存在不崩 / 删 T001 后 7→6、4→3、app 3→2）；过程踩 5 类坑（注释误贴 tickets.json 致 JSONDecodeError、`t.get(t["channel"])` 键变 None、赋值行尾逗号变元组、`self.report` 未定义、makedirs 建错目录）
- 周总结与反馈：[x] `notes/W1_周总结.md`（知识地图 + 测验反馈 + 下周调整）
- 周对账：D4 收尾顺延到 12-26；周测拖 1 天；下周 D5（12-28）起：报错名进错题本、写完一个方法跑一次、收尾当天做完
- 模拟面试 / JD 复检：12-26 起改为**按需**（用户要求时再做），本次不做
- 收尾（12-26）：笔记 [x]（notes/2026-12-25.md）简历日志 [x] 题库加卡 [x]（K031–K040，12-27 到期）时间记录 [x]

## 2026-12-28（D5：类型注解 + dataclass）
- 开场抽考 K029/K035/K023：**2/3 过**（K029 ✗ 报错名仍未答出，应为 UnboundLocalError → 重置 12-29；K035 ✓ 列表输出补成 ['x'] → 推 12-30；K023 ✓ 补 `if tags is None: tags = []` → 推 12-30）
- 先导测试（5 题，不计分）：1 错（以为注解会检查）、2 错（以为传 str 会报错）、3 半对、4/5 不会 → **结论：D5 全部从零讲**
- 板块1 类型注解是什么：**过**（`__annotations__`、`add("1","2")` 得 12、`x: int = "abc"` 能跑；自测 TypeError 归因对）
- 板块2 容器类型注解：**过**（题 8 全对；题 6/7 注解写到赋值后一行、题 9 `Dict[str,int]`→`dict[str,int]`、`Optional[str]`→`str | None` 纠正后过；mypy no-redef 验证）
- 板块3 注解用途 + mypy：**过**（mypy 3 条 arg-type/assignment 对上，no-redef 消失）
- 板块4 `@dataclass` 基础：**过**（repr/eq/缺参 TypeError 全对；自测普通类 False vs dataclass True 补答）
- 板块5 可变默认值 `field(default_factory=list)`：**过**（自测 a2.tags 为 [] 对；16 题报错原文 TypeError: non-default argument ... follows default argument）
- 板块6 L1 跟打 `day05/01_L1_mine.py`：**过**（68 行手敲，输出与 01 一致）
- 板块7 L2 改错 `day05/02_L2_fix.py`：**过**（补 @dataclass、field(default_factory=list)、`dict | None`；附加题 Order 通过）
- 板块8 L3 作业 `day05/03_L3_homework.py`：**过**（3 题输出 + mypy Success；踩坑：`list[dict[str,int]]` 与混合数据不符、orders 缺注解致 arg-type、int|str + int 报 operator，用 int() 修）
- 板块9 业务变形 `day05/04_business.py`：**过**（输出/JSON 5 字段/mypy Success/路径不存在返回 []；纠正：json.load 读两次、build_report 返回 dict 而非 Report、字段名 unknow、对象用 dict 下标、datetime 未导入）
- 收尾：笔记 [x]（notes/2026-12-28.md，含对象属性 vs dict 下标专节）简历日志 [x] 题库加卡 [x]（K041–K050，12-30 到期）时间记录 [x]

## 2026-12-29（D6：装饰器）
- 回顾 D5（新方式试行）：7 点主动回忆 3 全对 / 4 半对（optional 写法、mypy 细节、__eq__ 拼成 __eql__）/ 3 未过（Optional 写法、field(default_factory=list)）；「挑错题说坑」一步漏做；结论：方式可行，明天坑必须自己说
- 先导测试 5 题（不计分）：1 ✓、2/4/5 不会 → D6 从零讲
- 板块1 函数是一等公民 + 闭包：**过**（apply/make_multiplier/make_counter 输出全对 + 自测 11 101）
- 板块2 最简单的装饰器：**过**（@log_call 与 bye = log_call(bye) 跑通；追问 say_hi = log_call(say_hi) 为何无输出 → 讲清 def 只创建函数对象、函数体调用时才执行）
- 板块3 wrapper 透传参数：**过**（位置 + 关键字参数双路径输出 5；补 [返回] 打印）
- 板块4 functools.wraps：**过**（不加 __name__ 为 wrapper、__doc__ 为 None；加后 add / 两数相加）
- 板块5 带参数的装饰器三层：**过**（@repeat(3) 3 次 hi + add 透传；自测纠正 hi 指向 wrapper 不是 decorator）
- 板块6 L1 跟打 `day06/01_L1_mine.py`：**过**（6 段结构全对；改 4 处：`[调用]` 空格、`args=`、`[结果]`、slow_sum(200000) 多敲一个 0 致结果差 100 倍）
- 板块7 L2 改错 `day06/02_L2_fix.py`：**过**（补 return wrapper、wrapper(*args/**kwargs) + 转发、repeat 最外层 return decorator；附加题 show_name 用通用写法）
- 板块8 L3 作业 `day06/03_L3_homework.py`：**过**（timer 补 wraps 与 200000；retry 改为保存 last_error 并 re-raise，两段验证通过；count_calls 初始值挪出函数体、补调用 func）
- 板块9 业务变形 `day06/04_business.py`：**过**（三层装饰器叠加；纠正：计数挪到查工单后、target.get 用圆括号、status 用 .get 兜底、except ValueError、英文冒号）
- 收尾：笔记 [x]（notes/2026-12-29.md）简历日志 [x] 题库加卡 [x]（K051–K060，12-31 到期）时间记录 [x]

## 2026-12-30（D7：异步 asyncio）
- 开场回顾 6 题（旧版口头回忆，D6 装饰器闭卷）：3 半对 / 3 错（名字指向原函数、缺闭包定义、报错写成 NameError、wraps 方向反、@repeat(3) 等价写法、wrapper.count 作用域）；当天按用户要求改规则：**LangChain 前每日回顾改为选择/判断题 6 道（4 单选 + 2 判断），覆盖此前全部知识，不做「说坑」、不抽题库**，12-31 起执行
- 先导测试 5 题（不计分）：1 ✓（10s、排队顺序执行）、2/3/4 不会、5 方向对 → D7 从零讲
- 板块1 协程基础：**过**（输出 hello / 0.205s / 5 / `<class 'coroutine'>` + never awaited 警告；自测“不知道”→ 补讲 print(coro) 与三种驱动方式）
- 板块2 gather / create_task：**过**（练习文件含 await 跑通；自测口头漏 await 判错并讲清 `<coroutine object gather>`；追问 `print(foo())` 为何不执行）
- 板块3 异常与超时：**过**（try/except → return_exceptions 列表 → wait_for TimeoutError 全对；问 `raise` 语义已讲）
- 板块4 阻塞陷阱：**过**（`time.sleep` 0.6s vs `asyncio.sleep` 0.3s 实测；自测改法 `to_thread(sync_job())` 传成协程对象已纠；用户反馈“问题描述不清楚”）
- 板块5 综合并发统计：**过**（gather 4 工单 + 坏工单，成功 4 失败 1；格式两处：`处理 T001` 空格、`成功: X | 失败: Y`；用户反馈自测表述不完整）
- 板块6 L1 跟打 `day07/01_L1_mine.py`：**过**（首版漏 `main_mixed` 整段 + 5 处差异，补后输出逐行一致）
- 板块7 L2 改错 `day07/02_L2_fix.py`：**过**（三处改对输出 `结果: 42` / `['A 完成', 'B 完成']` / `问候完成`；附加题 async 装饰器补 `wraps`）
- 板块8 L3 作业 `day07/03_L3_homework.py`：**过**（初版把结果拼进列表输出，改为 `f"[串行] {results} ..."` 列表打印、统计单独一行；三题输出全对）
- 板块9 业务变形 `day07/04_business.py`：**过**（修 5 处：`main` 里 `await asyncio.run(...)` → `await run_all(...)`；`open` 移进 try；接住 `wait_for` 返回值；循环变量赋值 → `enumerate` 索引改；`"007"` → `SLOW_ID`；输出 6 ok + T007 timeout 0.53s；`reports/d7_report.json` ok=6 timeout=1）
- 收尾：笔记 [x]（notes/2026-12-30.md）简历日志 [x] 题库加卡 [x]（K061–K070，01-01 到期）时间记录 [x]
