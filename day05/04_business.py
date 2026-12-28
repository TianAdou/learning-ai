# D5 · 业务变形：用 dataclass 重构工单模型
# 数据：day02/tickets.json（7 条，T007 缺 status）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day05\04_business.py
#
# 背景：原来的工单是 dict 传来传去，字段名写错不报错、print 出来一团糟。
#       现在改成 dataclass：字段和类型写在类里，__init__ / __repr__ / __eq__ 自动生成。
#
# 任务：
# 1) 定义 @dataclass Ticket：ticket_id: str, channel: str, status: str = "open"
#    - close(self) -> None：status 改成 "closed"
# 2) 写 load_tickets(path: str) -> list[Ticket]
#    - 读 JSON（utf-8），每个 dict 转成 Ticket；缺 status 的填 "unknown"
#    - 文件不存在 / JSON 损坏：打印提示，返回 []
# 3) 定义 @dataclass Report：
#    total: int, open: int, closed: int, unknown: int, by_channel: dict[str, int]
#    - 写 build_report(tickets: list[Ticket]) -> Report
# 4) main：
#    - 读 day02/tickets.json，建 Report，print(report)
#    - 打印一行摘要：总工单: 7 | open: 4 | closed: 2 | unknown: 1
#    - 把报告写成 reports/d5_report.json（提示：dataclasses.asdict(report)）
#
# 验收：
# 1) 控制台输出：
#    Report(total=7, open=4, closed=2, unknown=1, by_channel={'app': 3, 'wechat': 3, 'phone': 1})
#    总工单: 7 | open: 4 | closed: 2 | unknown: 1
# 2) reports/d5_report.json 存在且 5 个字段与 Report 一致
# 3) 把 DATA 临时改成不存在的路径再跑：不崩，打印「数据文件不存在: ...」
import datetime
import json
import os
from dataclasses import dataclass, asdict

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE_DIR, "day02", "tickets.json")
OUT = os.path.join(BASE_DIR, "reports", "d5_report.json")


@dataclass
class Ticket:
    ticket_id:str
    channel:str
    status:str="open"
    def close(self) -> None:
        self.status="closed"

@dataclass
class Report:
    total:int
    open:int
    closed:int
    unknown:int
    by_channel:dict[str, int]



def load_tickets(path: str) -> list[Ticket]:
    try:
        with open(path, "r", encoding="utf-8") as f:
            tickets=json.load(f)
            for ticket in tickets:
                if "status" not in ticket:
                    ticket["status"] = "unknown"
            return [Ticket(**ticket) for ticket in tickets]
    except FileNotFoundError:
        print("数据文件不存在:", path)
        return []
    except json.JSONDecodeError:
        print("数据文件格式错误:", path)
        return []

def build_report(tickets: list[Ticket]) -> Report:
    by_channel:dict[str,int]={}
    for t in tickets:
        by_channel[t.channel]=by_channel.get(t.channel, 0) + 1
    return Report(
        total=len(tickets),
        open = sum(1 for t in tickets if t.status=="open"),
        closed = sum(1 for t in tickets if t.status=="closed"),
        unknown = sum(1 for t in tickets if t.status=="unknown"),
        by_channel=by_channel
    )


def main() -> None:
    path = DATA
    tickets = load_tickets(path)
    report = build_report(tickets)
    print(report)
    print(f"总工单: {report.total} | open: {report.open} | closed: {report.closed} | unknown: {report.unknown}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(asdict(report), f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
