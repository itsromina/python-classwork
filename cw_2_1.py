# q1

# def prime_num(num):
#     if num <= 1:
#         print("It's not a prime number")
#         return
#     if num == 2:
#         print("It's a prime number")
#         return
#     for i in range(2, int(num ** 0.5) + 1):
#         if num % i == 0:
#             print("It's not a prime number")
#             return
#     print("It's a prime number")
#
#
# user_num = int(input("Enter a number: "))
# prime_num(user_num)


# qs2
# user_input=input("enter the numbers: ")
# int_user_list = [int(user_input) for user_input in user_input.split()]
#
#
# def sum_numbers(*nums):
#     return sum(int_user_list)
#
#
# print(sum_numbers(int_user_list))


# qs3
# name=input("enter your name: ") or "not entered"
# age = input("how old are u? ") or "not entered"
# address = input("where do u live? ") or "not entered"
#
#
# def infor(name, age, address):
#     print(f"{name} is {age} years old and lives in {address}")
#
#
# infor(name,age,address)


# qs4
# def math_op(a, b, op='sum'):
#     if op == "sum":
#         print(a + b)
#     elif op == "sub":
#         print(a - b)
#     elif op == "mul":
#         print(a * b)
#     else:
#         print(a / b)
#
#
# math_op(10,20,'sub')


# qs5
# def even_num(number):
#     return number % 2 == 0
#
#
# print(even_num(22))


# qs6
# def calc_aver():
#     try:
#         user_input = input("enter your numbers: ")
#         numbers = [float(x.strip()) for x in user_input.split()]
#         if len(numbers) == 0:
#             print("its empty!")
#             return None
#         average = sum(numbers) / len(numbers)
#         return average
#     except ValueError:
#         print("enter numbers not char")
#         return None
#
#
# result = calc_aver()
# if result is not None:
#     print(result)


# qs7
# file1=open("qs7.txt")
# lines = file1.readlines()
# numbers = []
# words = []
# for line in lines:
#     number = ''
#     word = ''
#     for i in line:
#         if ord(i) >= 48 and ord(i) <= 57:  ##its a num
#             if (word != ''):
#                 words.append(word)
#             word = ""
#             number += i
#         else:  ##it is not a num
#             if ord(i) == 32:
#                 words.append(word)
#                 word = ""
#             else:
#                 word += i
#             if number != "":
#                 numbers.append(int(number))
#             number = ""
# print(words)
# print(numbers)
# print(sum(numbers)/len(numbers))


# q8
# favorite_user = input("enter your favorite names: ")
# favorite_txt = open('./favorite.txt', 'at')
# favorite_txt.write(favorite_user)
# favorite_txt.close()
# name = input("enter the words: ")
# name_list = name.split()
# names = []
# for n in name_list:
#     names.append(n)
# favorite_txt = open('./favorite.txt')
# fav_line = favorite_txt.readlines()
# for word in fav_line:
#     words = word.split()
# for f_name in names:
#     if f_name in words:
#         print("its already there!")
#     else:
#         favorite_txt = open('./favorite.txt', 'at')
#         favorite_txt.write(f_name)
#         favorite_txt.close()
#         print("success")
# with open("./favorite.txt") as f:
#     print(f.readlines())


# q9
# # with open("./qs8.txt",'xt')as f:
# try:
#     with open("./qs8.txt") as f:
#         content = f.read()
#         if content.strip() == "":
#             raise Exception("its empty")
#         else:
#             print(content)
# except Exception as e:
#     print(e)


# qs10
# user_list=input("enter the char: ").split()
#
#
# def my_func():
#     try:
#         num = int(input("enter a number: "))
#         print(user_list[num])
#     except ValueError:
#         print("its not a number!")
#     except IndexError:
#         print("its empty")
#     except:
#         print("idkkkkk")
#
#
# my_func()


# qs11


# qs12
# user = input("how are u feeling today ")
#
#
# def user_status(status="ur status", user_msg=""):
#     with open("./qs12,w") as f:
#         f.write(status + user_msg)
#     with open("./qs12") as r:
#         reading = r.read()
#     return reading
#
#
# print(user_status(user_input))
