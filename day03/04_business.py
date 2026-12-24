# day03/04_business.py
# 业务变形：客服工单统计（读 day02/tickets.json，7 条，T007 缺 status 字段）
# 运行（根目录）：.venv\Scripts\python.exe day03\04_business.py
# 要求：写完 3 个任务 + 底部最后一问（自己的话写）

import json

with open("tickets.json", "r", encoding="utf-8") as f:
    tickets = json.load(f)

# ============================================================
# 任务 1：count_channels(tickets, status=None)
#   status 默认 None -> 统计全部工单的渠道数
#   status="open"    -> 只统计 open 工单的渠道数（T007 没 status，用 .get，别用 []）
# 期望输出：
#   count_channels(tickets)            -> {'app': 3, 'wechat': 3, 'phone': 1}
#   count_channels(tickets, "open")    -> {'app': 2, 'phone': 1, 'wechat': 1}
# ============================================================
def count_channels(tickets,status=None):
    result={}
    for ticket in tickets:
        ch =ticket["channel"]
        if status is None or ticket.get("status") == status:
            result[ch]=result.get(ch,0)+1
    return result
print(count_channels(tickets))
print(count_channels(tickets, "open"))
# ============================================================
# 任务 2：group_ids(tickets, status=None)
#   返回 {渠道: [工单号]} 用 setdefault
# 期望：
#   group_ids(tickets, "open") -> {'app': ['T001', 'T003'], 'phone': ['T004'], 'wechat': ['T005']}
#   group_ids(tickets)         -> 自己算出来再验证
# ============================================================
def group_ids(tickets,status =None):
    result={}
    for ticket in tickets:
        ch = ticket["channel"]
        if status is None or ticket.get("status") == status:
            result.setdefault(ch, []).append(ticket["ticket_id"])
    return result
print(group_ids(tickets, "open"))
print(group_ids(tickets))
# ============================================================
# 任务 3：build_report(tickets, **options)
#   用 **kwargs 接选项：
#     label    默认 "日报"
#     with_ids 默认 False
#   返回 {"label": ..., "count": {...}}；with_ids=True 时再加 "ids": {...}
# 期望：
#   build_report(tickets)                        -> {'label': '日报', 'count': {...}}
#   build_report(tickets, label="周报", with_ids=True) -> 多出 ids 字段，label 是周报
#   提示：kwargs 是字典，用 options.get("label", "日报") 取值
# ============================================================
def build_report(tickets,**options):
    label =options.get("label", "日报")
    with_ids = options.get("with_ids", False)
    if with_ids:
        return {"label": label, "count": count_channels(tickets), "ids": group_ids(tickets)}
    else:
        return {"label": label, "count": count_channels(tickets)}
print(build_report(tickets))
print(build_report(tickets, label="周报", with_ids=True))
# ============================================================
# 最后一问（写自己的话）：
# 为什么带默认值的参数必须写在参数列表右边？def f(a=1, b) 到底哪里不合法？
# ============================================================
# 函数的默认参数是从左到右复制的，所以带默认值的参数必须写在参数列表的右边，否则会报错，因为 Python 会先复制默认参数，然后才开始处理后续的参数。
