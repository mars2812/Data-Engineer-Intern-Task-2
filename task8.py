'''Task 8: Extend the Dog class with a counter (class variable) that tracks how many dogs have been created so far.'''
class Dog:
    species = "Canine"
    count = 0
    
    def __init__(self, name):
        self.name = name
        Dog.count += 1

dog1 = Dog("Kaali")
dog2 = Dog("Charli")
dog3 = Dog("Kaalu")
dog4 = Dog("Murphy")
print(Dog.count)  