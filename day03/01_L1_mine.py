def send_notice(user,channel="app"):
    return f"已通过{channel}通知{user}"

print("--- 1. 默认参数 ---")
print(send_notice("小明"))
print(send_notice("小明","sms"))
print(send_notice("小明",channel="mail"))

def add_wrong(item,box=[]):
    box.append(item)
    return box

print("--- 2. 默认参数陷阱 ---")
print(add_wrong(1))
print(add_wrong(2))

def add_right(item,box=None):
    if box is None:
        box=[]
    box.append(item)
    return box

print(add_right(1))
print(add_right(2))


def sum_all(*args):
    total = 0
    for n in args:
        total+=n
    return total

print("--- 3. *args ---")
print(sum_all(1,2,3))
print(sum_all(10,20,30,40))
print(type(sum_all(1)),sum_all())

def make_order(order_id,**kwargs):
    order ={"order_id":order_id}
    order.update(kwargs)
    return order

print("--- 4. **kwargs ---")
print(make_order("A001",amount=120,status="已支付"))
print(make_order("A002"))

def log_event(*args,**kwargs):
    print("位置参数：",args,"关键参数:",kwargs)

log_event(1,2,x=3)

def min_max(nums):
    return min(nums),max(nums)

print("--- 5. 返回多值 ---")
low,high = min_max([3,1,9,5])
print(low,high)
res = min_max([3,1,9,5])
print(res,type(res))


counter=0

def bump():
    global counter
    counter +=1

print("--- 6. 作用域 ---")
print("调用前：",counter)
bump()
bump()
print("调用后：",counter)

def outer():
    name="外层"
    def inner():
        return "我是"+name
    return inner()

print(outer())

def apply(nums,func):
    return [func(n) for n in nums]
print("--- 7. 函数作参数 & lambda ---")

print(apply([1,2,3],lambda n:n*10))
print(apply([1,2,3],lambda n:n+1))
