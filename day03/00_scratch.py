# def order_info(order_id,status="待支付"):
#     return order_id,status
# info=order_info(123456)
# print(info)
# info2=order_info(123456,status="已支付")
# print(info2)
#
# def add_wrong(item, box=[]):
#     box.append(item)
#     return box
#
# print(add_wrong(1))   # [1]
# print(add_wrong(2))   # [1, 2]  ← 不是 [2]！
#
# def add_right(item, box=None):
#     if box is None:
#         box = []
#     box.append(item)
#     return box
# print(add_right(1))
# print(add_right(2,box=[]))
# print(add_right(2))

# def f(x,box=[]):
#     box.append(x)
#     return box
#
# print(f(1))
# print(f(2,[]))
# print(f(3))

# def add(item,box=None):
#     if box is None:
#         box = []
#     box.append(item)
#     return box
#
# print(add(1))
# print(add(2))


# def sum_all(*args):
#     print("args 是:", args, type(args))
#     total = 0
#     for n in args:
#         total += n
#     return total
# #
# print(sum_all(1, 2, 3)   )       # args = (1, 2, 3)   tuple
# sum_all(10, 20, 30, 40)   # args = (10, 20, 30, 40)
# sum_all()                 # args = () 空元组，total 是 0

# def total(*args):
#     return sum(args)
# print(total(1,2,3))
# print(total(5,5))
# print(total())
#
# def build_profile(name,**kwargs):
#     profile={"name":name}
#     profile.update(kwargs)
#     return profile
# print(build_profile("小李", age=22, city="郑州"))
#
# def g(*args, **kwargs):
#     print(args,kwargs)
#
# g(1,2,x=3,y=4)
#
# def total (*args):
#     print(type(args))
#     args.append(4)
#     return sum(args)
#
# print(total(1,2,3))

# def div_info(a,b):
#     return a//b,a%b
# q,r = div_info(17,5)
# print(q,r)
#
# def count_pos_neg(nums):
#     pos=0
#     neg=0
#     for n in nums:
#         if n>0:
#             pos+=1
#         elif n<0:
#             neg+=1
#     return pos,neg
# pos,neg=count_pos_neg([3,-1,0,-4])
# print(pos,neg)
#
# res =div_info(17,5)
# print(res)
# print(type(res))
# x,y,z = div_info(17,5)

# def f():
#     x=10
#     return x
# print(x)

counter =0
def dump():
    return counter+1
for _ in range(5):
    counter = dump(counter)
print(counter)
#为什么 counter = counter + 1 不写 global 会报 UnboundLocalError 而不是 NameError
#