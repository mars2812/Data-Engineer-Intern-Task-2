'''Task 9: Create a class MathOps with:
        
an instance method square(self, x)
a classmethod cube(cls, x)
a staticmethod is_even(x)'''
class MathOps:
    def square(self, x):
        return x ** 2
    
    @classmethod
    def cube(cls, x):
        return x ** 3
    
    @staticmethod
    def is_even(x):
        return x % 2 == 0

ops = MathOps()
print(ops.square(5))     
print(ops.square(8))
print(MathOps.cube(3))
print(MathOps.cube(6))   
print(MathOps.is_even(4)) 
print(MathOps.is_even(7))