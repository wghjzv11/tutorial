from abc import ABCMeta, abstractmethod

# -------------테스트용 -------------- #
import sys
from io import StringIO
sys.stdin = StringIO("""Heraldo Memelli 8135627
2
100 80""")
input = sys.stdin.readline
# -------------테스트용 -------------- #

class Book(object, metaclass=ABCMeta):
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @abstractmethod
    def display(): pass


# Write MyBook class
class MyBook(Book):

    def __init__(self, title, author, price):
        super().__init__(title, author)
        self.price = price

    def display(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: {price}")


title = input()
author = input()
price = int(input())
new_novel = MyBook(title, author, price)
new_novel.display()