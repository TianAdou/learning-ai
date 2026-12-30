# D7 · 业务变形：并发工单巡检（gather + wait_for + 异常收集）
#
# 背景：运营每天要巡检全部工单，每条调用一次远程接口（这里用 asyncio.sleep 模拟延迟）。
#       7 条工单串行要 7 × 0.2s = 1.4s，要求并发执行；其中 T007 的接口特别慢（0.6s），
#       单条超时 0.5s 记为超时，不能拖垮整批。
#
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day07\04_business.py
#
# 数据：day02/tickets.json（7 条，T007 缺 status）
#
# 任务：
# 1) load_tickets(path) -> list[dict]：读 JSON；FileNotFoundError / json.JSONDecodeError
#    打印中文提示并返回 []
# 2) async def check_ticket(ticket: dict) -> dict：
#    - ticket_id == "T007" 时 await asyncio.sleep(0.6)，其余 await asyncio.sleep(0.2)
#    - 返回 {"ticket_id": ..., "channel": ..., "status": ...}；缺 status 用 "unknown"
# 3) async def safe_check(ticket: dict) -> dict：
#    - 用 asyncio.wait_for(check_ticket(ticket), timeout=0.5)
#    - 成功：结果 dict 补上 "ok": True
#    - 超时（asyncio.TimeoutError）：返回
#      {"ticket_id": ticket.get("ticket_id"), "ok": False, "error": "超时"}
# 4) async def run_all(tickets: list[dict]) -> list[dict]：
#    - asyncio.gather(*(safe_check(t) for t in tickets), return_exceptions=True)
#      （注意 * 解包；return_exceptions=True 兜住意外异常）
#    - 如果某项是 Exception（safe_check 也没兜住的），替换成
#      {"ticket_id": "?", "ok": False, "error": str(item)}
# 5) async def main() -> None：
#    - tickets = load_tickets(DATA)；为空则 print("没有工单，退出") 后 return
#    - print(f"工单数: {len(tickets)}")
#    - t0 = time.perf_counter()；results = await run_all(tickets)；elapsed = ...
#    - 每条打印一行：成功 f"{ticket_id} ok {channel} ({status})"；失败 f"{ticket_id} timeout"
#    - print(f"成功: {ok_count} | 超时: {timeout_count} | 耗时: {elapsed:.2f}s")
#    - 写 reports/d7_report.json（目录不存在先 os.makedirs(..., exist_ok=True)）
#
# 报告结构（reports/d7_report.json）：
# {
#   "date": "2026-12-30",
#   "total": 7,
#   "ok": 6,
#   "timeout": 1,
#   "elapsed": 0.51,
#   "results": [
#     {"ticket_id": "T001", "ok": true, "channel": "app", "status": "open"},
#     {"ticket_id": "T007", "ok": false, "error": "超时"}
#   ]
# }
# date 用 datetime.date.today().isoformat()
#
# 验收：
# 1) 控制台：工单数 7；6 行 ok + T007 timeout；"成功: 6 | 超时: 1 | 耗时: 0.5xs"（约 0.5s，不能 ≥1.4s）
# 2) reports/d7_report.json 字段与上面一致，ok=6、timeout=1
# 3) 把 DATA 临时指向不存在的文件：打印数据文件不存在提示，不崩，不写报告
# 4) check_ticket 里只有 async def + await asyncio.sleep + 拼 dict，不出现 try/except

import asyncio
import datetime
import json
import os
import time

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE_DIR, "day02", "tickets.json")
OUT = os.path.join(BASE_DIR, "reports", "d7_report.json")

TIMEOUT = 0.5
NORMAL_DELAY = 0.2
SLOW_ID = "T007"
SLOW_DELAY = 0.6


def load_tickets(path: str) -> list[dict]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            tickets = json.load(f)
        return tickets
    except FileNotFoundError:
        print("数据文件不存在")
        return []
    except json.JSONDecodeError:
        print("数据文件 JSON 解码错误")
        return []


async def check_ticket(ticket: dict) -> dict:
    if ticket.get("ticket_id") == SLOW_ID:
        await asyncio.sleep(SLOW_DELAY)
    else:
        await asyncio.sleep(NORMAL_DELAY)
    return {"ticket_id": ticket.get("ticket_id"), "channel": ticket.get("channel"), "status": ticket.get("status", "unknown")}


async def safe_check(ticket: dict) -> dict:
    try:
        result=await asyncio.wait_for(check_ticket(ticket), timeout=TIMEOUT)
        result["ok"]=True
        return result
    except asyncio.TimeoutError:
        return {"ticket_id": ticket.get("ticket_id"), "ok": False, "error": "超时"}



async def run_all(tickets: list[dict]) -> list[dict]:
    result =await asyncio.gather(*(safe_check(t) for t in tickets),return_exceptions=True)
    for i,item in enumerate(result):
        if isinstance(item, Exception):
            result[i] = {"ticket_id": "?", "ok": False, "error": str(item)}
    return result


async def main() -> None:
    tickets = load_tickets(DATA)
    if not tickets:
        print("没有工单，退出")
        return
    print(f"工单数: {len(tickets)}")
    t0 = time.perf_counter()
    result = await run_all(tickets)
    elapsed = time.perf_counter() - t0
    ok_count=sum(1 for item in result if item["ok"])
    timeout_count=sum(1 for item in result if not item["ok"])
    for item in result:
        if item["ok"]:
            print(f"{item['ticket_id']} ok {item['channel']} ({item['status']})")
        else:
            print(f"{item['ticket_id']} timeout")
    print(f"成功: {ok_count} | 超时: {timeout_count} | 耗时: {round(elapsed, 2)}s")
    report = {
        "date": datetime.date.today().isoformat(),
        "total": len(tickets),
        "ok": ok_count,
        "timeout": timeout_count,
        "elapsed": round(elapsed, 2),
        "results": result
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    asyncio.run(main())
