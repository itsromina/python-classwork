# import random
#
#
# class Human:
#     def __init__(self, first_name, last_name, age, phone, email):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.age = age
#         self.phone = phone
#         self.email = email
#
#
# class Student(Human):
#     student_ids = []
#
#     def __init__(self, first_name, last_name, age, phone, email, average):
#         super().__init__(first_name, last_name, age, phone, email)
#
#         self.average = average
#         self.id = self.create_id()
#
#     @classmethod
#     def create_id(cls):
#
#         while True:
#             student_id = random.randint(10000, 10500)
#
#             if student_id not in Student.student_ids:
#                 Student.student_ids.append(student_id)
#                 break
#
#         return student_id
#
#
# class Teacher(Human):
#     teacher_ids = []
#
#     def __init__(self, first_name, last_name, age, phone, email):
#         super().__init__(first_name, last_name, age, phone, email)
#         # print("init")
#         self.teacher_id = self.create_id()
#
#     @classmethod
#     def create_id(cls):
#
#         while True:
#             teacher_id = random.randint(20000, 20500)
#
#             if teacher_id not in Teacher.teacher_ids:
#                 Teacher.teacher_ids.append(teacher_id)
#                 break
#
#         return teacher_id
#
#
# teacher1 = Teacher("reza", "gholami", "38", "0912111111", "reza@gmail.com")
#
# print(teacher1.create_id())
# print(teacher1.teacher_id, Teacher.teacher_ids)
# print(teacher1.create_id())
# print(teacher1.teacher_id, Teacher.teacher_ids)
# print(teacher1.create_id())
# print(teacher1.teacher_id, Teacher.teacher_ids)
# print(teacher1.create_id())
# print(teacher1.teacher_id, Teacher.teacher_ids)
