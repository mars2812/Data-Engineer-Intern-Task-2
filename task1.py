
#Task 1: Create a class Book with attributes title and author. Then create two different objects from this class and print their details.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    def __str__(self):
        return f"{self.title} by {self.author}"

book1 = Book("1984", "George Orwell")
book2 = Book("Dune", "Frank Herbert")
print(book1)
print(book2)