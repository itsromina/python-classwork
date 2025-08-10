# def sum_num(*args):
#     numbers = []
#     total = 0
#     for num in args:
#         numbers.append(num)
#     index6 = numbers.index(6)
#     target = 9
#     last_index9 = -1
#     for i, item in enumerate(numbers):
#         if item == target:
#             last_index9 = i
#     if index6 < last_index9:
#         for i in range(len(numbers)):
#             if i < index6 or i > last_index9:
#                 total += numbers[i]
#     return total
#
#
# print(sum_num(1, 2, 3,9,6,5,4,2,6,5,6,9,1,6))




# q2
# def fibo_num(n):
#     try:
#         if n < 0:
#             print("not in range")
#             raise ValueError("enter a correct number")
#         elif n == 0 or n == 1:
#             return n
#         return fibo_num(n - 1) + fibo_num(n - 2)
#     except ValueError as e:
#         print(e)
#
#
# print(fibo_num(4))




# q3
# def color_check(*color):
#     colors = []
#     for c in color:
#         if c[0].islower:
#             f_color = c[0].upper() + c[1:]
#             colors.append(f_color)
#         else:
#             color.append(c)
#     return colors
#
#
# print(color_check("red", "green", "Blue", "yellow", "Orange "))