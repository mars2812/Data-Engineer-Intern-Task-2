#Task 2: Write a Laptop class with attributes brand and price. Create 3 objects and store them in a list. Print the list in a readable way (e.g., Dell - $800).
class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    
    def __str__(self):
        return f"{self.brand} - ${self.price}"

laptops = [
    Laptop("Dell", 800),
    Laptop("HP", 750),
    Laptop("Apple", 1200)
]

for laptop in laptops:
    print(laptop)
