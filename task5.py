'''Task 5: Write a class DataSize with init, str, and add so you can add two DataSize objects and print them nicely.'''
class DataSize:
    def __init__(self, size, unit="MB"):
        self.size = size
        self.unit = unit
    
    def __str__(self):
        return f"{self.size} {self.unit}"
    
    def __add__(self, other):
        if self.unit == other.unit:
            return DataSize(self.size + other.size, self.unit)
        return None

# Usage
size1 = DataSize(5, "GB")
size2 = DataSize(3, "GB")
 
size3 = DataSize(10, "GB")
size4 = DataSize(3, "GB")

print(size1 + size2) 
print(size2 + size3)  