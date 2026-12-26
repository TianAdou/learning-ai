# W1 周测 · 业务任务：客服工单周报生成器
#
# 场景：你是客服系统开发。运营每周五要一份工单周报，数据来自客服系统导出的
#       day02/sample.json。以前人工统计，现在要你写个脚本，一条命令出报告。
#
# 你要交付：
#   1. 控制台打印一份人看的周报摘要
#   2. 生成 reports/ticket_report.json，给下游系统消费
#   3. 数据文件缺失/损坏时不能崩，给提示后正常退出
#
# 规则：闭卷，不翻 day01~day04 的代码，不查 AI。写完直接运行，对照底部「业务验收」。
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe tests\weekly\W1_weekly.py

import json
import os
import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_PATH = os.path.join(BASE_DIR, "day02", "sample.json")
REPORT_DIR = os.path.join(BASE_DIR, "reports")
REPORT_PATH = os.path.join(REPORT_DIR, "ticket_report.json")


def load_tickets(path):
    """读取工单导出文件，返回工单列表（list）。

    业务要求：
      - 正常：返回 list
      - 文件不存在：打印「数据文件不存在: <路径>」，返回 []
      - 文件内容不是合法 JSON：打印「数据文件损坏: <路径>」，返回 []
    """
    # TODO: 在这里写
    try:
        with open(path,"r",encoding="utf-8") as f:
            tickets = json.load(f)
            return tickets
    except FileNotFoundError:
        print(f"数据文件不存在: {path}")
        return []
    except json.JSONDecodeError:
        print(f"数据文件损坏: {path}")
        return []


class TicketReport:
    """工单周报。把工单列表加工成报告，并负责保存和展示。"""

    def __init__(self, tickets):
        # TODO: 保存工单列表
        self.tickets = tickets
        self.report = self.build()

    def query(self, **conditions):
        """按任意字段筛选工单，返回匹配的工单列表。

        业务要求：
          - 支持任意个条件，如 query(channel="app", status="open")
          - 工单缺少某个字段时，该条件视为不匹配（脏数据不能被算进结果）
          - 不传条件时返回全部工单
        """
        result=[]
        for ticket in self.tickets:
            ok=True
            for key,value in conditions.items():
                if ticket.get(key)!=value:
                    ok=False
                    break
            if ok:
                result.append(ticket)
        return result




    def build(self):
        """生成周报 dict，结构见文件底部「报告结构」。"""
        # TODO: 在这里写
        report ={}
        report["date"]=datetime.date.today().isoformat()
        report["total"]=len(self.tickets)
        report["open"]=len([ticket for ticket in self.tickets if ticket.get("status")=="open"])
        report["closed"]=len([ticket for ticket in self.tickets if ticket.get("status")=="closed"])
        report["missing_status"]=len([ticket for ticket in self.tickets if ticket.get("status") is None])
        by_channel={}
        for t in self.tickets:
            ch=t["channel"]
            by_channel[ch]=by_channel.get(ch,0)+1
        report["by_channel"]=by_channel
        open_by_channel={}
        for t in self.tickets:
            ch =t["channel"]
            if t.get("status")=="open":
                open_by_channel[ch]=open_by_channel.get(ch,0)+1
        report["open_by_channel"]=open_by_channel
        report["open_tickets"]=[{"ticket_id":ticket["ticket_id"],"channel":ticket["channel"]} for ticket in self.tickets if ticket.get("status")=="open"]
        return report
    def save(self, path):
        """把周报写成 JSON 文件：中文不转义、缩进 2、UTF-8。

        提示：目录不存在先建目录 os.makedirs(os.path.dirname(path), exist_ok=True)
        """
        # TODO: 在这里写
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path,"w",encoding="utf-8") as f:
            json.dump(self.report, f, ensure_ascii=False, indent=2)

    def __str__(self):
        """返回控制台摘要文本（多行），格式见「业务验收」。"""
        # TODO: 在这里写
        return (f"=== 工单周报 {self.report['date']} ===\n"
                f"总工单: {self.report['total']} | open: {self.report['open']} | closed: {self.report['closed']} | 缺状态: {self.report['missing_status']}\n"
                f"渠道分布: {', '.join(f'{k}={v}' for k, v in self.report['by_channel'].items())}\n"
                f"open 工单: {', '.join(t['ticket_id'] for t in self.report['open_tickets'])}")


def main():
    tickets = load_tickets(DATA_PATH)
    # TODO: 数据为空直接返回；否则建 TicketReport，打印摘要，保存报告
    if not tickets:
        return
    report =TicketReport(tickets)
    print(report)
    report.save(REPORT_PATH)


if __name__ == "__main__":
    main()


# ===============================================================
# 报告结构（reports/ticket_report.json 的字段）
# ===============================================================
# {
#   "date": "2026-12-25",                     # 当天日期，取 datetime.date.today().isoformat()
#   "total": 7,                                # 工单总数
#   "open": 4,                                 # status == "open" 的数量
#   "closed": 2,                               # status == "closed" 的数量
#   "missing_status": 1,                       # 缺 status 字段的数量（脏数据）
#   "by_channel": {"app": 3, "wechat": 3, "phone": 1},       # 各渠道总量
#   "open_by_channel": {"app": 2, "wechat": 1, "phone": 1},  # 各渠道 open 数
#   "open_tickets": [                          # open 工单清单，只留工单号和渠道
#     {"ticket_id": "T001", "channel": "app"},
#     {"ticket_id": "T003", "channel": "app"},
#     {"ticket_id": "T004", "channel": "phone"},
#     {"ticket_id": "T005", "channel": "wechat"}
#   ]
# }
#
# ===============================================================
# 业务验收（写完运行，逐条对照）
# ===============================================================
# 1. 控制台输出（渠道顺序不限，键值对一致即可）：
#    === 工单周报 2026-12-25 ===
#    总工单: 7 | open: 4 | closed: 2 | 缺状态: 1
#    渠道分布: app=3, wechat=3, phone=1
#    open 工单: T001, T003, T004, T005
#
# 2. 生成 reports/ticket_report.json，字段和值与「报告结构」一致
#    （date 用当天日期，JSON 里中文不被转义成 \uXXXX）
#
# 3. 把 DATA_PATH 临时改成不存在的文件再跑：不崩溃，打印「数据文件不存在: ...」
#
# 4. 验证不是硬编码：复制 day02/sample.json 为 tests/weekly/sample.json，
#    删掉 T001 那条，把 DATA_PATH 临时指向 sample.json 再跑：
#    total 变 6、open 变 3、by_channel 的 app 变 2、open_tickets 少 T001。
#    验证完把 DATA_PATH 改回 day02/sample.json。
