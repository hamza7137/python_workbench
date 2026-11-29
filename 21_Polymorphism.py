# Polymorphism - Different behaviour for the functions with same name

'''
The word "polymorphism" means "many forms", and in programming it refers to 
methods/functions/operators with the same name that can be executed on many objects or classes.

Polymorphism refers to the ability of the same method or operation to behave differently based on object or context. 
It mainly includes compile-time and runtime polymorphism.
'''

print("---------------------------------------------------------------------------------")

# 1. Compile-time Polymorphism

'''
Compile-time polymorphism, also known as static polymorphism, occurs when the method or 
operation to be executed is determined before program execution. 

Languages such as Java and C++ support it through method overloading, whereas 
Python does not directly support traditional compile-time method overloading.

Example: This code demonstrates overloading-like behavior using variable length arguements.

Explanation:

*numbers parameter allows the method to accept any number of arguments.
sum() function adds all the supplied values.
Same method handles different numbers of arguments without defining multiple methods.
Provides overloading-like flexibility but is not true compile-time polymorphism.
'''

class Calculator:
    def add(self, *numbers):
        return sum(numbers)


calc = Calculator()

print(calc.add(5))
print(calc.add(5, 10))
print(calc.add(5, 10, 15))

print("---------------------------------------------------------------------------------")

# 2. Runtime Polymorphism (Overriding)

'''
Also known as dynamic polymorphism, occurs when the method implementation is determined during program execution 
based on the actual object. Python achieves this through method overriding, 

where child classes provide their own implementations of inherited methods.

Example: The following code demonstrates runtime polymorphism using method overriding.

Explanation:

Animal defines the sound() method inherited by Dog and Cat.
Both child classes override the inherited method with their own implementations.
Same method call produces different outputs depending on the object.
Python selects the appropriate implementation at runtime.
'''

class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


animals = [Dog(), Cat(), Animal()]

for animal in animals:
    animal.sound()

print("---------------------------------------------------------------------------------")