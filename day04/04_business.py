# D4 · 业务变形：用类封装工单统计
# 数据：day02/sample.json（7 条，T007 缺 status）
# 运行：cd D:\PythonProject\Learning-AI
#       .venv\Scripts\python.exe day04\04_business.py
import os
print("当前工作目录:", os.getcwd())

import json

# 读数据（已写好，不用改）
# 用 __file__ 定位项目根，不依赖终端/IDE 的工作目录
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "day02", "sample.json"), "r", encoding="utf-8") as f:
    tickets = json.load(f)


# 任务 1：写类 TicketProcessor
#   __init__(self, tickets) 保存工单列表
#   count_by_channel(self, status=None) -> 返回 {渠道: 数量}
#   open_ids(self) -> 返回 status == "open" 的工单号列表
#   要求：把 D3 的函数版逻辑搬进类的方法里，访问实例数据都要写 self.
# 任务 2：给 TicketProcessor 加一个 __str__，
#   返回 f"TicketProcessor({len(self.tickets)} 条工单)"
class TicketProcessor:
    def __init__(self,tickets):
        self.tickets = tickets
    def count_by_channel(self, status=None):
        channel={}
        for ticket in self.tickets:
            if status is None or ticket.get("status")==status:
                ch =ticket["channel"]
                channel[ch] = channel.get(ch,0) + 1
        return channel
    def open_ids(self):
        return [ticket["ticket_id"] for ticket in self.tickets if ticket.get("status")=="open"]
    def __str__(self):
        return f"TicketProcessor({len(self.tickets)} 条工单)"




# 任务 3：用这个类：
#   p = TicketProcessor(tickets)
#   print(p.count_by_channel())
#   print(p.count_by_channel("open"))
#   print(p.open_ids())
#   print(p)          # 触发 __str__

p =TicketProcessor(tickets)
print(p.count_by_channel())
print(p.count_by_channel("open"))
print(p.open_ids())
print(p)
# 最后一问：为什么这里适合用类，而不是像 D3 那样写三个独立函数？
# （提示：从「数据」和「操作」的关系想）
# 数据和操作绑定在一起。tickets 在创建实例时传入并存到 self.tickets，之后 count_by_channel()、open_ids() 直接用，不用每次调用都把数据当参数传；不同数据集各建一个实例，互不干扰（D3 的函数版每次都得 count_channels(tickets, ...) 把数据递进去）。
