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
    pass

class TicketReport:
    def __init__(self, tickets):
        pass

    def query(self, **conditions):
        pass

    def build(self):
        pass

    def save(self, path):
        pass

    def __str__(self):
        pass


def main():
    pass


if __name__ == "__main__":
    main()
