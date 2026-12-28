# W1 周测 · 独立复写验证
# 规则：不看 W1_weekly.py、不看对话记录，凭记忆写完。
# 验收：同 W1_weekly.py 底部 4 条（摘要格式 / ticket_report.json 8 字段 / 路径不存在不崩 / 删 T001 数字跟着变）。
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe tests\weekly\W1_retry.py

import json
import os
import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(BASE_DIR, "day02", "tickets.json")
REPORT_PATH = os.path.join(BASE_DIR, "reports", "ticket_report.json")


def load_tickets(path):
    try:
        with open(path,"r",encoding="utf-8") as f:
            ticket = json.load(f)
            return ticket
    except FileNotFoundError:
        print(f"数据文件不存在：{path}")
        return []
    except json.JSONDecodeError:
        print(f"数据文件格式错误：{path}")
        return []

class TicketReport:
    def __init__(self, tickets):
        self.tickets =tickets
        self.report = self.build()

    def query(self, **conditions):
        result=[]
        for ticket in self.tickets:
            ok =True
            for key,value in conditions.items():
                if ticket.get(key)!=value:
                    ok=False
                    break
            if ok:
                result.append(ticket)
        return result

    def build(self):
        report = {}
        report["date"] = datetime.date.today().isoformat()
        report["total"] = len(self.tickets)
        report["open"] = len([ticket for ticket in self.tickets if ticket.get("status") == "open"])
        report["closed"] = len([ticket for ticket in self.tickets if ticket.get("status") == "closed"])
        report["missing_status"] = len([ticket for ticket in self.tickets if ticket.get("status") is None])
        by_channel = {}
        for t in self.tickets:
            ch = t["channel"]
            by_channel[ch] = by_channel.get(ch, 0) + 1
        report["by_channel"] = by_channel
        open_by_channel = {}
        for t in self.tickets:
            ch = t["channel"]
            if t.get("status") == "open":
                open_by_channel[ch] = open_by_channel.get(ch, 0) + 1
        report["open_by_channel"] = open_by_channel
        report["open_tickets"] = [{"ticket_id": ticket["ticket_id"], "channel": ticket["channel"]} for ticket in
                                  self.tickets if ticket.get("status") == "open"]
        return report

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.report, f, ensure_ascii=False, indent=2)

    def __str__(self):
        return (f"=== 工单周报 {self.report['date']} ===\n"
                f"总工单: {self.report['total']} | open: {self.report['open']} | closed: {self.report['closed']} | 缺状态: {self.report['missing_status']}\n"
                f"渠道分布: {', '.join(f'{k}={v}' for k, v in self.report['by_channel'].items())}\n"
                f"open 工单: {', '.join(t['ticket_id'] for t in self.report['open_tickets'])}")


def main():
    tickets =load_tickets(DATA_PATH)
    if not tickets:
        return
    report = TicketReport(tickets)
    print(report)
    report.save(REPORT_PATH)

if __name__ == "__main__":
    main()
