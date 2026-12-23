# day02/04_business.py
# 运行方式（必须在 Learning-AI 根目录下执行）：
#   cd D:\PythonProject\Learning-AI
#   .venv\Scripts\python.exe day02\04_business.py
#
# 业务场景：客服工单数据存在 day02/tickets.json 里（7 条，其中 T007 缺 status 字段）。
# 数据不是代码里写死的，而是从文件读出来的 —— 真实业务就是这样。

import json

# 先读文件（这行已写好，直接跑就能看到 7 条工单）
with open("tickets.json", "r", encoding="utf-8") as f:
    tickets = json.load(f)

print("工单总数:", len(tickets))

# ============ 任务 1 ============
# 统计每个渠道（channel）的工单数，打印结果：
#   期望：{'app': 3, 'wechat': 3, 'phone': 1}
# 提示：D1 的 count.get(ch, 0) + 1
# 在这里写：
count={}
for t in tickets:
    ch = t["channel"]
    count[ch]=count.get(ch,0)+1
print(count)
# ============ 任务 2 ============
# 统计每个渠道下 status 为 "open" 的工单数，打印结果：
#   期望：{'app': 2, 'phone': 1, 'wechat': 1}
# 注意：T007 没有 status 字段！用 t["status"] 会 KeyError，必须用 t.get("status") 兜底
# 提示：先 if t.get("status") == "open": 再计数
# 在这里写：
count2={}
for t in tickets:
    if t.get("status")=="open":
        ch = t["channel"]
        count2[ch]=count2.get(ch,0)+1
print(count2)

# ============ 任务 3 ============
# 把任务 1 和任务 2 的结果合成一个 dict，写到 day02/channel_report.json：
#   {"all": {...任务1结果...}, "open": {...任务2结果...}}
# 要求：ensure_ascii=False, indent=2
# 写完后重新打开读一遍，确认文件内容正确（json.load 再 print）

# 在这里写：
result={"all": count, "open": count2}
with open("channel_report.json","w",encoding="utf-8") as f:
    json.dump(result,f,ensure_ascii=False,indent=2)
with open("channel_report.json","r",encoding="utf-8") as f:
    data = json.load(f)
    print(data)

# ============ 最后一问 ============
# 为什么读文件要写 with open(...) as f，而不是 f = open(...) 然后 f.close()？
# 用你自己的话写在这里：
# 答：with open(...) as f 是 Python 的上下文管理器，会自动处理文件的打开和关闭，避免了忘记关闭文件导致的资源泄漏问题。
# 而 f = open(...) 然后 f.close() 需要手动关闭文件，
# 如果忘记关闭文件，就会导致资源泄漏，影响程序的性能和稳定性。
