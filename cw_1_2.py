# print('"hello,world!"')


# q1
# age=input("enter the age of 3 ppl: ")
# age_list = age.split(' ')
# a = []
# for ppl_age in age_list:
#     a.append(int(ppl_age))
# maxim = 0
# minim = a[0]
# for x in a:
#     if x > maxim:
#         maxim = x
#     else:
#         minim = x
# print(f"the max age is {maxim} and the min age is {minim}")
#
#
# q2
# import operator
#
# first_number = int(input("enter a number: "))
# second_number = int(input("enter another number: "))
# sum_res = operator.add(first_number, second_number)
# sub_res = operator.sub(first_number, second_number)
# mul_res = operator.mul(first_number, second_number)
# div_res = operator.truediv(first_number, second_number)
# mod_res = first_number // second_number
# print(f"the sum is {sum_res}, the sub is{sub_res}, the mul is{mul_res}and the div is {div_res} and the the mod is {mod_res}")
#
#
#
# q3
# name= input("enter your name: ")
# f_name = input("enter your  family name: ")
# age = input("enter your age: ")
# print(f" hello {name} {f_name} u are {age} years old")
#
#
# q4
# password=input("enter the password: ")
# special_char = ['!', '@', '#', '$', '&', '*']
# length = len(password) >= 8
# h_upper = any(char.isupper() for char in password)
# h_lower = any(char.islower() for char in password)
# h_digit = any(char.isdigit() for char in password)
# h_special = any(char in special_char for char in password)
# if length and h_digit and h_lower and h_upper and h_special:
#     print("good pass")
# else:
#     print("not a good pass")
# -----------------
# while True:
#     user_pass = input("please inter ur password and it should contains uppercase letters and numbers and ?!@#$%^&* ")
#     random_things = ["?", "!", "@", "#", "$", "%", "^", "&", "*"]
#     lenght = len(user_pass)
#     has_upper = False
#     has_digit = False
#     has_random = False
#     for i in user_pass:
#         if i.isupper():
#             has_upper = True
#         if i.isdigit():
#             has_digit = True
#         if i in random_things:
#             has_random = True
#     if lenght < 8:
#         print("u need more characters")
#         continue
#     if not has_upper:
#         print("u need atleast one uppercase letter")
#         continue
#     if not has_digit:
#         print("u need to put a number")
#         continue
#     if not has_random:
#         print("ur password need to contain random charactors")
#         continue
#     print("ur password is valid yeayyyy")
#     break
#
#
#
#   q5
# import random
#
# guess = int(input("enter a number between 1 to 20: "))
# computer = random.randint(1, 20)
# while True:
#     if guess < 1 or guess > 20:
#         print("not in range")
#         break
#     if guess > computer:
#         print("smaller")
#     elif guess < computer:
#         print("bigger")
#     else:
#         print("winner")
#         break
#     guess = int(input("try again: "))
#
#
#
# q6
# first = input("enter the first str: ")
# second = input("enter the second str: ")
# res_one = second[:2] + first[2:]
# res_two = first[:2] + second[2:]
# print(f"{res_one} , {res_two}")
#
#
#
#
# q7
# h_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# first = h_list[0]
# print(first)
# last = h_list[-1]
# print(last)
# h_list.sort()
# print(h_list)
# h_list.append(10)
# print(h_list)
# h_list.reverse()
# print(h_list)
#
#
#
#
# q8
# number=int(input("enter the rows number: "))
# for i in range(1, number + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()
#
#
#
#   q9
# mul_list=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# user_list = input("enter the numbers: ")
# user_list_int = [int(user_list) for user_list in user_list.split()]
# i = []
# for x in user_list:
#     i.append(int(x))
# for a in i:
#     for b in mul_list:
#         mul_number = a * b
#         print(mul_number, end=" ")
#     print()
#
#
#
#
# q10
# number=input("enter the numbers: ")
# number_list = [int(number) for number in number.split()]
# even_nums = []
# odd_nums = []
# for num in number_list:
#     if num % 2 == 0:
#         even_nums.append(num)
#     else:
#         odd_nums.append(num)
# print(even_nums)
# print(odd_nums)
#
#
#
#
# q11

# numbers = input("enter your numbers: ")
# numbers_list = numbers.split()
# i = []
# for x in numbers_list:
#     i.append(int(x))
# length = len(i)
# nums_sum = sum(i)
# print(nums_sum / length)
# s = 0
# count = 0
# for num in i:
#     s += num
#     count += 1
# avg = s / count
# print(f"your average is {avg}")
#
#
#
#
#
# q12
# user_sentence = input("enter a  sentence: ")
# length = len(user_sentence)
# print(length)
# user_reverse = user_sentence[::-1]
# print(user_reverse)
# words = user_sentence.split()
# for w in words:
#     print(f"{w} {len(w)}")
