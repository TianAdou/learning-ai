# 简历增量日志

**规则**：每天收尾 22:05–22:15 写一行。写「今天做出来什么、能写进简历的一句话」，不写「今天学了什么」。

格式：`日期 | 做出来的东西 | 可写进简历的表述`

---

- 2026-12-22 | 完成 Python 字典/推导式/嵌套数据 7 个板块练习（L1 跟打、L2 改错 3 处、L3 三道题、客服工单业务变形），本地 git 提交并推送 GitHub 仓库 `TianAdou/learning-ai` | 熟悉 Python 字典与列表套字典数据处理，能独立完成分组统计/多条件过滤；掌握 Git 基础工作流（init / commit / push）
- 2026-12-23 | 完成文件读写 + JSON + 异常处理 7 个板块：读 orders.json 统计并写回 result.json、safe_load 容错函数、tickets.json 渠道统计报告（含缺字段兜底） | 能读写 JSON 文件并做容错处理（FileNotFoundError / JSONDecodeError / KeyError），会用 with 上下文管理器与 try/except；能处理真实接口常见的数据缺失场景
- 2026-12-24 | 完成 Python 函数进阶 8 个板块：默认参数与可变默认值陷阱、*args/**kwargs、返回多值解包、作用域与 global；业务变形用函数重构了工单统计（count_channels / group_ids / build_report） | 能写出带默认参数、变长参数和容错的函数，理解可变默认值陷阱与作用域规则；能用函数封装 JSON 数据统计逻辑
- 2026-12-25 | 完成 Python 类与对象 7 板块 + W1 周测：`TicketProcessor` 工单统计类（`__init__` / `self` / `__str__`），独立交付工单周报生成器 `tests/weekly/W1_weekly.py`（读 JSON → 统计 → 生成 `reports/ticket_report.json` + 控制台摘要，含文件缺失/损坏容错） | 能用类封装业务数据与统计逻辑（实例属性、`__str__`）；能独立写带容错的 JSON 报表生成脚本
- 2026-12-28 | 完成类型注解 + dataclass 9 个板块：mypy 静态检查通过；用 dataclass 重构工单模型 `day05/04_business.py`（`Ticket` / `Report` + `load_tickets` 容错 + `build_report` + `asdict` 写 `reports/d5_report.json`） | 能用 dataclass 建模并配合 mypy 做静态类型检查；能处理 JSON 序列化（`asdict`）、缺字段兜底与文件容错
- 2026-12-29 | 完成 Python 装饰器 9 个板块：闭包与 `nonlocal`、`@deco` 本质、`*args/**kwargs` 透传、`functools.wraps`、带参三层装饰器；业务变形 `day06/04_business.py` 用 `@log_call @timer @retry(3)` 叠加装饰工单处理函数（模拟网络抖动重试 + 工单不存在异常捕获） | 能写日志/计时/重试类装饰器并理解 `@` 语法等价变换；能用装饰器在不改函数体的情况下给业务函数加横切能力（日志、耗时、重试）
- 2026-12-30 | 完成异步 asyncio 9 个板块：协程 async/await、gather 并发与 return_exceptions 异常收集、create_task、wait_for 超时、to_thread 兜阻塞；业务变形 day07/04_business.py 并发巡检 7 条工单（T007 超时被 wait_for 切掉，整批 0.53s，写 reports/d7_report.json） | 能用 asyncio 写并发 I/O 任务并处理超时/异常：gather 批量并发并保序、wait_for 单条超时兜底、return_exceptions 统计成功失败；能写 async 装饰器
