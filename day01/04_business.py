# ============================================================
# Day 1 · 业务变形
# 场景：你在一家电商公司的客服系统组。
# 老板丢给你 6 条工单，让你按"渠道"统计各有多少条，
# 并且把还处于 open 状态的工单号挑出来。
# ============================================================

tickets = [
    {"ticket_id": "T001", "channel": "app",     "status": "open"},
    {"ticket_id": "T002", "channel": "wechat",  "status": "closed"},
    {"ticket_id": "T003", "channel": "app",     "status": "open"},
    {"ticket_id": "T004", "channel": "phone",   "status": "open"},
    {"ticket_id": "T005", "channel": "wechat",  "status": "open"},
    {"ticket_id": "T006", "channel": "app",     "status": "closed"},
]

# 任务 1：统计每个渠道的工单数
# 期望：{"app": 3, "wechat": 2, "phone": 1}
channel_count = {}
# 在这里写：
for t in tickets:
    channel_count[t["channel"]]=channel_count.get(t["channel"],0)+1
print(channel_count)

# 任务 2：挑出所有 status == "open" 的工单号
# 期望：["T001", "T003", "T004", "T005"]
open_ids = []
# 在这里写：
for t in tickets:
    if t["status"]=="open":
        open_ids.append(t["ticket_id"])
print(open_ids)
# 任务 3（进阶）：返回每个渠道下 open 状态的工单号
# 期望：{"app": ["T001", "T003"], "phone": ["T004"], "wechat": ["T005"]}
# 提示：先过滤 open，再按 channel 归类
open_by_channel = {}
# 在这里写：
for t in tickets:
    if t["status"]=="open":
        open_by_channel.setdefault(t["channel"],[]).append(t["ticket_id"])
print(open_by_channel)
# ------------------------------------------------------------
# 写完后，在下面用 2 行写下"为什么这么写"：
#
# 为什么任务 1 要用 dict.get(s, 0) + 1，而不是 count[s] += 1？
# 答：第一次出现s时，count[s]会报错keyError,没有办法进行运算。并且程序错误，使用dict.get(s, 0)时如果键不存在时会返回后边的默认值0
# ------------------------------------------------------------
