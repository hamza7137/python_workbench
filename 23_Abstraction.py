# Abstraction

'''
An abstract class provides a common structure for related classes by defining methods that subclasses must implement. 
Python uses the abc module to create abstract classes, which can also contain concrete methods for sharing common functionality.

Creating an Abstract Class

It provides the abc module, which contains the ABC class and abstractmethod decorator. 
We can inherit from ABC and use @abstractmethod to define methods that subclasses must implement.

Example: This example creates an abstract class Shape with an abstract method area() and a concrete subclass Rectangle.
'''

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    def describe(self):
        return f"Area: {self.area()}"


class Rectangle(Shape):

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rect = Rectangle(4, 5)

print(rect.area())
print(rect.describe())