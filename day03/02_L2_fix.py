# day03/02_L2_fix.py
# L2 改错：下面有 3 处错误（有先后顺序，前一处不修跑不到后一处）
# 每修好一处，在该处的 "# 错在哪：" 下面写四行：
#   1) 错在哪一行
#   2) 报错原文（最后一行）
#   3) 为什么错
#   4) 怎么改的
# 运行（根目录）：.venv\Scripts\python.exe day03\02_L2_fix.py

# ---- 错误 1 ----
# 期望：每次调用 add_item 都得到一个新列表，输出 [1] 然后 [2]
def add_item(item, box=None):
    if box is None:
        box=[]
    box.append(item)
    return box

print(add_item(1))
print(add_item(2))
# 错在哪：

# ---- 错误 2 ----
# 期望：f(1) 返回 11（b 用默认值 10）
def f(a=1, b=10):
    return a + b

print(f(1))
# 错在哪：

# ---- 错误 3 ----
# 期望：调用三次 bump 后，打印 counter 为 3
counter = 0

def bump():
    global counter
    counter = counter + 1
    return counter

bump()
bump()
bump()
print(counter)
# 错在哪：

# ---- 附加题 ----
# 写出一个函数 stats(nums)，返回 (总和, 平均值) 两个值，调用方解包接收并打印
# 示例数据 nums = [10, 20, 30]，期望输出：总和 60 平均值 20.0
# 附加题答案：
def stats(nums):
    total =sum(nums)
    average = total / len(nums)
    return total, average
total, average = stats([10, 20, 30])
print("总和", total, "平均值", average)
