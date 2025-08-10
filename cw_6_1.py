# qs1
# class User:
#     @property
#     def password(self):
#         raise AttributeError
#
#     @password.setter
#     def password(self, passw):
#         if not isinstance(passw, str):
#             raise TypeError
#         if len(passw) < 8:
#             raise ValueError
#         self._password = passw
#
#
# first_user = User()
# first_user.password = "rominamahmood"


# qs2
# class Author:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email
#
#     def show_info(self):
#         return f"{self.name}\n{self.email}"
#
#
# class Book:
#     def __init__(self, book_id, book_title, book_price, authors):
#         self.id = book_id
#         self.title = book_title
#         self.price = book_price
#         self.authors = authors
#
#     def show_info(self):
#         authors_info = ""
#         for author in self.authors:
#             authors_info += author.show_info() + ","
#         return f"{self.id}\n{self.title}\n{self.price}\n{self.authors}"
#
#
# class PrintedBook(Book):
#     def __init__(self, book_id, book_title, book_price, authors, page_counter):
#         super().__init__(book_id, book_title, book_price, authors)
#         self.page = page_counter
#
#     def show_info(self):
#         some_info = super().show_info()
#         return f"{some_info}\n{self.page}"
#
#
# class Ebook(Book):
#     def __init__(self, book_id, book_title, book_price, authors, file_size):
#         super().__init__(book_id, book_title, book_price, authors)
#         self.file_size = file_size
#
#     def show_info(self):
#         some_info = super().show_info()
#         return f"{some_info}\n{self.file_size}"
#
#
# person1 = Author("romina", "romina@gmail.com")
# person2 = Author("elena", "eli@gmail.com")
# pbook = PrintedBook(1, "math", 1200, [person1], 19)
# elecbook = Ebook(2, "physics", 1500, [person2], 91)
# print(pbook.show_info())

# qs3 #????
# class Score():
#     def __init__(self,amount):
#         if not isinstance(amount,int):
#             raise TypeError
#         self.amount=amount
#     def __str__(self):
#         return f"score:{self.amount} points"
#     def __add__(self,another_number):
#         if isinstance(another_number,Score):
#             return Score(self.amount+another_number.amount)
#     def __sub__(self,another_number):
#         if isinstance(another_number,Score):
#             return Score(self.amount-another_number.amount)


# qs4
# class Posts:
#     def __init__(self, text):
#         self.text = text
#         self.likes = 0
#         self.shares = 0
#
#     def like(self):
#         self.likes += 1
#
#     def share(self):
#         self.shares += 1
#
#
# class Profile:
#     def __init__(self, name, email, join_date):
#         self.name = name
#         self.email = email
#         self.date = join_date
#         self.posts = []
#
#     def create_post(self, text):
#         post = Posts(text)
#         self.posts.append(post)
#
#     def view_posts(self):
#         return list(map(lambda post: post.text, self.posts))
#
#
# class PremiumProfile(Profile):
#     def __init__(self, name, email, join_date):
#         super().__init__(name, email, join_date)
#
#     def view_likes_shares(self):
#         total_likes = sum(map(lambda post: post.likes, self.posts))
#         total_shares = sum(map(lambda post: post.shares, self.posts))
#         return {
#             "total_likes": total_likes,
#             "total_shares": total_shares
#         }
#
#     def delete(self, post_num):
#         if 0 <= post_num < len(self.posts):
#             del self.posts[post_num]
#
#     def edit(self, post_num, new_text):
#         if 0 <= post_num < len(self.posts):
#             self.text[post_num].text = new_text
#
#
# class StandardProfile(Profile):
#     def __init__(self, name, email, join_date):
#         super().__init__(name, email, join_date)
#
#
# def create_profile(name, email, join_date, role):
#     if role == "premium":
#         return PremiumProfile(name, email, join_date)
#     else:
#         return StandardProfile(name, email, join_date)
#
#
# user = create_profile("romina", "romina@gmail.com", 1384, "premium")
# user.create_post("love u!")
# user.posts[0].like()
# print(user.view_likes_shares())


# qs5
# class SchoolStaff:
#     def __init__(self, name, role):
#         self.name = name
#         self.role = role
#
#     def put_grade(self, student, grade):
#         if self.role != "teacher":
#             raise PermissionError
#         if not isinstance(grade, (int, float)) or not (0 <= grade <= 20):
#             raise ValueError
#         student.grade = grade
#         print(f"{student.name} became {grade} by{self.role} {self.name}")
#
#
# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grade = 0
#
#
# first_teacher = SchoolStaff("reza", "teacher")
# student1 = Student("romina")
# first_teacher.put_grade(student1,20)


# qs6
# class User:
#     def __init__(self, name, role):
#         self.name = name
#         self.role = role
#
#
# def check_role(allowed_roles):
#     def decorator(func):
#         def wrapper(self, user):
#             if user.role not in allowed_roles:
#                 print("no access!")
#                 return
#             return func(self, user)
#
#         return wrapper
#
#     return decorator
#
#
# class ProjectSystem:
#     @check_role("manager")
#     def delete(self, user):
#         print(f"{user.name} deleted")
#
#     def view(self, user):
#         print(f"{user.name} saw the project")
#
#
# manager = User("elena", "manager")
# developer = User("romina", "developer")
# system = ProjectSystem()
# system.view(manager)
# system.delete(developer)



# qs7
def limit_decorator(func):
    count=0
    def wrapper():
        if count<3:
            count+=1
            return func()
        else:
            print("u cant do it more")

    return wrapper
@limit_decorator
def my_function(text):
    print(text)
my_function("1")
# my_function("2")
# my_function("3")
# my_function("4")



# qs8
