# # qs1
# my_dict={}
# def ADD(key,value):
#     if key in my_dict:
#         print("it is already there")
#     else:
#         my_dict[key]=value
#         print("added successfully")
#         print(my_dict)
#
#
# def remove(key,value):
#     if key in my_dict:
#         if my_dict[key]==value:
#             del my_dict[key]
#             print("deleted successfully")
#         else:
#             print("u have entered wrong")
#     else:
#         print("couldnt find this key")
#     print(my_dict)
#
# for num in range(5):
#     key = input("enter the first number: ")
#     value = input("enter the second number: ")
#     action = input("enter what u wanna do: ")
#     if action=="add":
#         ADD(key,value)
#     elif action=="remove":
#         remove(key,value)
#     else:
#         print("cant do sth like this")




# q2
# data = ["banana" ,"banana" ,"orange" ,"apple" ,"banana" ,"apple"]
# counter={}
# for word in data:
#     counter[word]=counter.get(word,0)+1
# print(counter)


# # qs3
# student_info = {
# "Ali":(78 ,90 ,85),
# "Sara": (95 ,88 ,92),
# "Reza": (80 ,74 ,78),
#  "Mina": (85 ,89 ,91)
# }
# final_dict={}
# for name in student_info:
#     scores=student_info[name]
#     avg=sum(scores)/len(scores)
#     if avg>85:
#         final_dict[name]=round(avg,2)
# print(final_dict)



# qs4
# students = [("Ali", 80, 90, 70), ("Sara", 85, 95, 80), ("Reza", 75, 70, 60)]
# final=[]
# for info in students:
#     name=info[0]
#     grades=info[1:]
#     avg=sum(grades)/len(grades)
#     final.append((name,round(avg,2)))
#     final.sort(key=lambda x:-x[1])
# print(final)


# # qs5
# inventory = {
#     "apple": {"quantity": 50, "price": 2},
#     "banana": {"quantity": 30, "price": 1},
#     "orange": {"quantity": 20, "price": 3},
# }
# def analyze(inventory,threshold):
#     total=0
#     final={}
#     for name,info in inventory.items():
#         quantity=info["quantity"]
#         price=info["price"]
#         total+=quantity*price
#         if quantity*price<threshold:
#             final[name]=quantity
#     print(f"Total inventory value: {total}")
#     print(f"Low inventory products: {final} ")
# analyze(inventory,50)
# -------------------------------------------------------------
# inventory = {
#     "apple": {"quantity": 50, "price": 2},
#     "banana": {"quantity": 30, "price": 1},
#     "orange": {"quantity": 20, "price": 3},
# }
# def analyze(inventory,threshold):
#     total=0
#     final={}
#     for name,info in inventory.items():
#         quantity=info["quantity"]
#         price=info["price"]
#         total+=quantity*price
#     print(total)
#     low_inventory = dict(filter(
#         lambda x: x[1]["quantity"]* x[1]["price"] < threshold,
#         inventory.items()
#     ))
#     print(low_inventory)
#     for a in low_inventory.items():
#         print(f"")
# analyze(inventory,50)
# ----------------------------------------------------------------
# def price_invent(min_value):
#     invent = {
#         'apple': {'quantity': 50, 'price': 2},
#         'banana': {'quantity': 30, 'price': 1},
#         'orange': {'quantity': 20, 'price': 3}
#     }
#
#     finall_value = 0
#     all_product = []
#
#     for product in invent :
#         quantity = invent[product]['quantity']
#         price = invent[product]['price']
#         first_value = quantity*price
#         all_product.append((product, first_value))
#         finall_value += first_value
#     filtered_product = list(filter(lambda i: i[1] < min_value, all_product))
#     return finall_value, filtered_product
# total_value, list_Under = price_invent(50)
# print(f"total: {total_value}\nUndervalue: {list_Under}\n")
# # -------------------------------------------------------------------
