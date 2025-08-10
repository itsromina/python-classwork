# qs1
# from abc import ABC, abstractmethod
# from math import pi
# from math import sqrt
#
#
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         ...
#
#     @abstractmethod
#     def perimeter(self):
#         ...
#
#
# class Circle(Shape):
#     def __init__(self, radius):
#         if radius <= 0:
#             raise ValueError
#         self.radius = radius
#
#     def area(self):
#         area = pi * (self.radius ** 2)
#         return area
#
#     def perimeter(self):
#         perimeter = 2 * pi * self.radius
#         return perimeter
#
#
# class Rectangle(Shape):
#     def __init__(self, width, height):
#         if width <= 0 or height <= 0:
#             raise ValueError
#         self.width = width
#         self.height = height
#
#     def area(self):
#         area = self.width * self.height
#         return area
#
#     def perimeter(self):
#         perimeter = 2 * (self.width + self.height)
#         return perimeter
#
#
# class Triangle(Shape):
#     def __init__(self, a, b, c):
#         if a <= 0 or b <= 0 or c <= 0:
#             raise ValueError("All sides must be positive.")
#         self.a = a
#         self.b = b
#         self.c = c
#
#     def area(self):
#         s = self.perimeter() / 2
#         area = sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
#         return area
#
#     def perimeter(self):
#         perimeter = self.a + self.b + self.c
#         return perimeter
#
#
# circle1 = Circle(3)
# print(circle1.area())
# triangle = Triangle(7, 10, 15)
# print(triangle.area())


# qs2


# qs3


# qs4
# class Song:
#     def __init__(self, name, time, style):
#         self.name = name
#         self.time = time
#         self.style = style
#
#
# class Playlist:
#     def __init__(self, playlist_name):
#         self.playlist_name = playlist_name
#         self.songs_list = []
#
#     def add_song(self, new_song):
#         self.songs_list.append(new_song)
#
#     def remove_song(self, song_name):
#         for song in self.songs_list:
#             if song.name == song_name:
#                 self.songs_list.remove(song)
#                 print(f"{song_name} removed")
#                 return
#         print("couldnt find that")
#
#     def total_duration(self):
#         return sum(song.time for song in self.songs_list)
#
#     def show_playlist(self):
#         print(f"{self.playlist_name}:")
#         for song in self.songs_list:
#             print(f"{song.name} , {song.time}s, {song.style}")
#         print( self.total_duration())
#
#
# song1 = Song("Imagine", 360, "pop")
# song2 = Song("Let It Be", 180, "pop")
# song3 = Song("marg", 90, "pop")
# playlist1 = Playlist("my_favorite")
# playlist1.add_song(song3)
# playlist1.add_song(song2)
# playlist1.add_song(song1)
# playlist1.show_playlist()

# qs5
# from abc import ABC, abstractmethod
#
# class Employee(ABC):
#     def __init__(self, name):
#         self.name = name
#
#     @abstractmethod
#     def calculate_pay(self):
#         ...
#
# class HourlyEmployee(Employee):
#     def __init__(self, name, pay_for_each_hour, hours_work):
#         super().__init__(name)
#         self.pay_for_each_hour = pay_for_each_hour
#         self.hours_work = hours_work
#
#     def calculate_pay(self):
#         return self.pay_for_each_hour * self.hours_work
#
# class SalariedEmployee(Employee):
#     def __init__(self, name, monthly_salary):
#         super().__init__(name)
#         self.monthly_salary = monthly_salary
#
#     def calculate_pay(self):
#         return self.monthly_salary
#
# class Manager(SalariedEmployee):
#     def __init__(self, name, monthly_salary, extra_money):
#         super().__init__(name, monthly_salary)
#         self.extra = extra_money
#
#     def calculate_pay(self):
#         return self.monthly_salary + self.extra
#
# class Executive(Manager):
#     def __init__(self, name, monthly_salary, extra_money, bonus):
#         super().__init__(name, monthly_salary, extra_money)
#         self.bonus = bonus
#
#     def calculate_pay(self):
#         return super().calculate_pay() + self.bonus
#
# class Company:
#     def __init__(self, name):
#         self.name = name
#         self.employee_list = []
#
#     def hire(self, new_employee):
#         self.employee_list.append(new_employee)
#
#     def fire(self, employee_name):
#         for emp in self.employee_list:
#             if emp.name == employee_name:
#                 self.employee_list.remove(emp)
#                 print(f"{employee_name} has been fired.")
#                 return
#         print(f"{employee_name} doesn't work in this company.")
#
#     def raise_salary(self, employee_name, amount):
#         for emp in self.employee_list:
#             if emp.name == employee_name:
#                 if isinstance(emp, HourlyEmployee):
#                     emp.pay_for_each_hour += amount
#                 else:
#                     emp.monthly_salary += amount
#                 return
#         print(f"{employee_name} not found.")
#
#     def show_all_employees(self):
#         for emp in self.employee_list:
#             print(f"{emp.name} - Pay: {emp.calculate_pay()}")
#
#
# my_company = Company("sth")
#
#
# emp1 = HourlyEmployee("elena", 100, 160)
# emp2 = SalariedEmployee("romina", 5000)
# emp3 = Manager("Reza", 7000, 1000)
# emp4 = Executive("mohsen", 10000, 2000, 5000)
# my_company.hire(emp1)
# my_company.hire(emp2)
# my_company.hire(emp3)
# my_company.hire(emp4)
# my_company.show_all_employees()

# qs6
# class Logger:
#     def __init__(self, file_name):
#         self.file_name = file_name
#         self.file = open(self.file_name, 'a')
#         print(f"{self.file_name} opened.")
#
#     def write_log(self, message):
#         self.file.write(message+"\n")
#
#     def __del__(self):
#         if self.file:
#             self.file.close()
#             print(f"Log file {self.file_name} closed")
# logger=Logger("log.txt")
# logger.write_log("hello")
# del logger
# logger2=Logger("log2.txt")
# logger2.write_log("bye")
# del logger2
# -------------------------
# class Logger:
#     def __new__(cls, file_name):
#         instance = super().__new__(cls)
#         instance.file = open(file_name, "a")
#         return instance
#
#     def __init__(self, file_name):
#         self.file_name = file_name
#
#     def write_log(self, text):
#         self.file.write(text)
#
#     def __enter__(self):
#         return self
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         if not self.file.close:
#             self.file.close()
#             print("log file closed")
# with Logger("loging.txt") as logger:
#     logger.write_log("hello")

# qs7_part1
# def masahat_janebi_ostovane(radius,height):
#     """
#
#     :param radius: its the radius of ghaede which is circle
#     :param height: its the height of ostovane
#     :return: masahat janebi ostavane
#     """
#     return radius*3.14*height
# print(masahat_janebi_ostovane(3,10))
# # qs7_part2
# def adding_2_numbers(first_number, second_number):
#     """
#
#     :param first_number: it takes the a number
#     :param second_number: it takes another number
#     :return: this function returns 2 nuumbers
#     """
#     return first_number + second_number
#
#
# first_number = 1
# second_number = 2
# print(adding_2_numbers(first_number, second_number))
# # qs7_part3
