'''Task 7: Create a class Dog with a class variable species = "Canine". Each object should also have its own name. Demonstrate the difference by printing both.'''
class Dog:
    species = "Canine"  # Class variable
    
    def __init__(self, name):
        self.name = name  # Instance variable

dog1 = Dog("Charli")
dog2 = Dog("Kaali")
print(dog1.species) 
print(dog1.name)     
print(Dog.species)   
print(dog2.species)
print(dog2.name)