# Class method vs Static method in Python

'''
Class methods and static methods are special types of methods in Python that are bound to a class rather than its instances.

They are used when behavior logically belongs to the class but does not always require access to instance-specific data.
'''

# Class Method

'''
A class method is a method that receives the class itself as the first argument, conventionally named cls. 
It can access and modify class-level data and is often used to define factory methods. 

A factory method is a method that creates and returns an object of the class. 
It acts as an alternative constructor, allowing objects to be created in different ways.

Below is the syntax of class method:

class C:
    @classmethod
    def method(cls, arg1, arg2, ...):
        pass

Parameters:

cls: Reference to the class (automatically passed)
arg1, arg2, ...: Additional arguments as required

Example: This example uses a class method as a factory method to create an object 
using a birth year instead of directly passing age.
'''

from datetime import date

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls, name, year):
        return cls(name, date.today().year - year)

p = Person.from_birth_year("Jake", 2000)
print(p.name)
print(p.age)

# Static Method

'''
A static method is a method that does not receive self or cls automatically. 

It behaves like a normal function but is placed inside a class because it logically belongs there. 
It cannot access or modify class or instance data directly.

A utility function is a helper function that performs a task related to the class but does not 
depend on class-level or instance-level data.

Below is the syntax of static method:

class C:
    @staticmethod
    def method(arg1, arg2, ...):
        pass

Parameters:

arg1, arg2, ...: Regular function parameters
No self or cls is passed automatically

Example: This example defines a utility function inside a class to check whether a person is an adult.
'''

print("----------------------------------------------------")

class Person:
    def __init__(self, age):
        self.age = age

    @staticmethod
    def is_adult(age):
        return age >= 18

print(Person.is_adult(20))
p = Person(16)
print(p.is_adult(p.age))

