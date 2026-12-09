# builing comething closer to real world application

class Book():
  def __init__(self,title,author):
    self.title = title
    self.author = author
    self.is_available = True

class Member:
  def __init__(self,name,member_id):
    self.name = name
    self.member_id = member_id
    self.borrowed_books = []

class Library():
  def __init__(self):
    self.books = []

  def add_book(self,book):
    if book not in self.books:
      self.books.append(book)
      print("book added successfully")
    else:print("Book object already exists")
    
  def borrow_book(self,book,member):
    if book in self.books:
      if book.is_available:
        book.is_available = False
        member.borrowed_books.append(book)
        print("Book borrowed successfully")
      else: print("book already borrowed")
    else: print("Book not in library collection")
    
  def return_book(self,book,member):
    if book in self.books:
      if book.is_available==False and book in member.borrowed_books:
        book.is_available = True
        member.borrowed_books.remove(book)
        print("Book returned successfully")
      else: print("Book not ours or you are not the one who took it")
    else: print("Book not ours")



# Create books
book1 = Book("Python Crash Course", "Eric Matthes")
book2 = Book("Clean Code", "Robert Martin")

# Create members
member1 = Member("Devansh", 101)
member2 = Member("Rahul", 102)

# Create library
library = Library()

# # Add books
library.add_book(book1)
library.add_book(book2)

# # Borrow books
library.borrow_book(book1, member1)
library.borrow_book(book1, member2)

# # Return book
# library.return_book(book1, member1)