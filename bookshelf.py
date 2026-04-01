class Book: 
  def __init__(self, title, author):
    self.title = title
    self.author = author
  def get_title(self):
    return "Title: " + self.title
  def get_author(self):
    return "Author: " + self.author
pp = Book("Pride and Prejudice", "Jane Austen")
h = Book("Hamlet", "William Shakespeare")
wp = Book("War and Peace", "Leo Tolstoy")
print(pp.title)
print(h.author)
print(wp.get_title())