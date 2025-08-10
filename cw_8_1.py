# def requires_role(role):
#     def decorator(func):
#         def wrapper(self, *args, **kwargs, ):
#             if self.role != role:
#                 raise PermissionError("Access denied")
#             return func(self, *args, **kwargs)
#
#         return wrapper
#
#     return decorator
#
#
# class User:
#     def __init__(self, role):
#         self.role = role
#
#     def view_profile(self):
#         print("U can see your profile now")
#
#     def edit_profile(self):
#         print("edited successfully")
#
#     @requires_role("admin")
#     def delete_account(self):
#         print("deleted successfully!")
#
#
# user1 = User("admin")
# user2 = User("guest")
# user3 = User("user")
# user1.delete_account()
# user2.delete_account()
# user3.delete_account()

# qs2
# class PositiveIntigerException(Exception):
#     ...
#
# def check(func):
#     def wrapper(self, user, subject, score):
#         if score <= 0:
#             raise PositiveIntigerException("it must be positive!")
#         return func(self, user, subject, score)
#
#     return wrapper
#
#
# class ScoreSystem:
#     def __init__(self):
#         self.scores = {}
#
#     @check
#     def add_score(self, user, subject, score):
#         if user not in self.scores:
#             self.scores[user] = {}
#         if subject not in self.scores[user]:
#             self.scores[user][subject] = 0
#         self.scores[user][subject] += score
#
#     def show_scores(self):
#         return self.scores
#
#
# first_system = ScoreSystem()
#
#
# first_system.add_score("user1", "games", 120)
# first_system.add_score("user2", "games", 100)
# first_system.add_score("user1", "articles", 85)
# first_system.add_score("user1", "projects", 0)
# print(first_system.show_scores())


# class practice:
# class Address:
#     def __init__(self, data: dict):
#         self.data = data
#
#
# class User:
#     def __init__(self, name, address):
#         self.name = name
#         self.address = address
#
#
# address1 = Address({
#     "city": {
#         "ostan": {
#             "name": "tehran",
#             "country": "Iran"
#         },
#         "name": "karaj",
#         "population": 1000
#     },
#     "street": "azadi",
#     "Zipcode": 12345
# })
# address2 = Address({
#     "city": {
#         "ostan": {
#             "name": "khorasan",
#             "country": "Iran"
#         },
#         "name": "mashhad",
#         "population": 5000
#     },
#     "street": "ImamReza",
#     "Zipcode": 1001
# })
#
# print(address2.data["city"]["population"])
# print(address1.data["city"]["ostan"]["name"])
# print(address1.data["city"]["population"])
# address1.data["city"]["population"] = 2000
# print(address1.data["city"]["population"])
# del address2.data["city"]["population"]
# # print(address2.data["city"]["population"])
# print(address1.data["city"]["population"])
# address1.data["city"]["ostan"]["country"] = {"name": "Iran",
#                                              "continent": "Asia"
#                                              }


# qs3
# def custom_generator():
#     n = 1
#     while True:
#         digits_sum = sum(int(d) for d in str(n))
#         if digits_sum % 2 == 1:
#             yield n
#         n += 1
#
#
# is_divisible_by_5 = lambda x: x % 5 == 0
# filtered_iterator = filter(is_divisible_by_5, custom_generator())
# first_five_divisible_by_5 = [next(filtered_iterator) for num in range(5)]
# print(first_five_divisible_by_5)


# qs4
# class UserBatchProcessor:
#     def __init__(self, users, batch_size=3):
#         self._users = users
#         if batch_size < 1:
#             raise ValueError("it must be positive")
#         self.batch_size = batch_size
#
#     def get_batches(self):
#         ...
#
#     def total_batches(self):
#         ...
#
#     def has_remaining(self):
#         ...
#
#     def get_users(self):
#         ...

# qs5
# class Classroom:
#     def __init__(self):
#         self._grades = {}
#
#     def add_score(self, student: str, subject: str, score: int):
#         if student not in self._grades:
#             self._grades[student] = {}
#         self._grades[student][subject] = score
#
#     def get_student_average(self, student: str) -> float:
#         if student not in self._grades:
#             return -1
#         scores = self._grades[student].values()
#         valid_scores = list(filter(lambda x: x > 0, scores))
#         if not valid_scores:
#             return -1
#         total = sum(map(lambda x: x, valid_scores))
#         return total / len(valid_scores)
#
#     def __str__(self):
#         result = ""
#         for student in sorted(self._grades):
#             result += student + ": "
#             subjects = self._grades[student]
#             subject_scores = []
#             for subject in sorted(subjects):
#                 subject_scores.append(f"{subject}={subjects[subject]}")
#             result += ", ".join(subject_scores) + "\n"
#         return result
#
# classroom = Classroom()
# classroom.add_score('romina', 'math', 20)
# classroom.add_score('romina', 'physics', 18)
# classroom.add_score('elena', 'math', 19)
# classroom.add_score('elena', 'physics', 18)
# print(classroom)
# print( classroom.get_student_average('romina'))
# print( classroom.get_student_average('elena'))


# qs6
# from abc import ABC, abstractmethod
#
#
# class LibraryBase(ABC):
#     def __init__(self):
#         self._books = {}
#
#     @abstractmethod
#     def add_book(self, book):
#         pass
#
#     @abstractmethod
#     def remove_book(self, title):
#         pass
#
#     @abstractmethod
#     def get_book(self, title):
#         pass
#
#
# class SummaryMixin:
#     def display_summary(self):
#         for book in self._books.values():
#             print(f"Title: {book['title']}, Author: {book['author']}, Year: {book['year']}")
#
#
# class LibrarySystem(LibraryBase, SummaryMixin):
#     def add_book(self, book):
#         if book['title'] in self._books:
#             raise Exception("already there")
#         else:
#             self._books[book['title']] = book
#
#     def remove_book(self, title):
#         if title in self._books:
#             del self._books[title]
#         else:
#             raise KeyError("there is no sth like this")
#
#     def get_book(self, title):
#         return self._books.get(title)
#
#     def search_books_by_author(self, author):
#         return [book for book in self._books.values() if book['author'] == author]
#
#     @property
#     def total_books(self):
#         return len(self._books)
#
#
# library = LibrarySystem()
# book1 = {'title': 'title1', 'author': 'person1', 'year': 2001}
# book2 = {'title': 'title2', 'author': 'person2', 'year': 2002}
# book3 = {'title': 'title3', 'author': 'person3', 'year': 2003}
# library.add_book(book1)
# library.add_book(book2)
# library.add_book(book3)
# # library.add_book(book1)
# library.display_summary()
# for book in library.search_books_by_author('person1'):
#     print(book)
#
# print(library.get_book('title1'))
# library.remove_book('title2')
# library.display_summary()
#
# print(library.total_books)
# # library.remove_book('sth')


# qs7
# class WordAnalyzer:
#     def __init__(self, words):
#         self._words = words
#
#     def unique_letter_count(self):
#         return {word: len(set(word)) for word in self._words}
#
#     @property
#     def words(self):
#         return self._words
# analyze1=WordAnalyzer(["romina","elena","elaheh"])
# print(analyze1.unique_letter_count())
