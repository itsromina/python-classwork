# qs1
# class Student():
#     school_name = "hasti"
#
#     def __init__(self, name, grades):
#         self.name = name
#         self.grades = grades
#
#     def average(self):
#         print(sum(self.grades) / len(self.grades))
#
#     @classmethod
#     def change_school_name(cls, new_name):
#         cls.school_name = new_name
#
#     @staticmethod
#     def check_name():
#         pass
#
#
# student1 = Student("romina", [10, 11, 12])
# student1.average()

# qs2
# class Bankaccount():
#     def __init__(self, balance=0):
#         self.balance = balance
#         print("added successfully")
#
#     def deposit(self, money_amount):
#         if money_amount > 0:
#             self.balance += money_amount
#             print(f"u have {self.balance} in your account now")
#         else:
#             print("cant do sth like this")
#
#     def withdraw(self, money_amount):
#         if money_amount > self.balance or money_amount <= 0:
#             print("cant do sth like this")
#         else:
#             self.balance -= money_amount
#             print(f"u have {self.balance} in your account now")
#
#     def check_balance(self):
#         print(f"u have {self.balance} in your account now")
#
#
# romina = Bankaccount(1000)
# romina.withdraw(50)


# qs3
# class Rectangle():
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
#
#     def area(self):
#         a = self.length * self.width
#         return a
#
#     def perimeter(self):
#         p = 2 * (self.width + self.length)
#         return p
#
#
# first_shape = Rectangle(10, 5)
# print(first_shape.area())
# print(first_shape.perimeter())


# qs4
# class Book():
#     def __init__(self, title, author, price):
#         self.title = title
#         self.author = author
#         self.price = price
#
#
# my_books = [
#     Book("math", "person1", 1200),
#     Book("physics", "person2", 1300),
#     Book("chemistry", "person2", 1100),
#     Book("python", "person4", 1500)
# ]
#
#
# def cheapest_book(books, price):
#     for book in books:
#         if book.price < price:
#             return book
#
#
# result = cheapest_book(my_books, 1200)
# print(result.title)


# qs5
# class Employee():
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#
#     def describe(self):
#         print(f"{self.name} takes {self.salary}$")
#
#
# class Manager(Employee):
#     def __init__(self, name, salary, department):
#         Employee.__init__(self, name, salary)
#         self.department = department
#
#     def describe(self):
#         print(f"{self.name} takes {self.salary}$ in {self.department}")
#
#
# first_person = Employee("romina", 10_000_000)
# # first_person.describe()
# second_person = Manager("elena", 1000, "idk")
# # second_person.describe()
# for names in [first_person, second_person]:
#     names.describe()