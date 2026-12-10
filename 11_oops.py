# Class and Object

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("John", 22)
student1.display()


# Inheritance

class Animal:

    def sound(self):
        print("Animals make sounds")


class Dog(Animal):

    def bark(self):
        print("Dog barks")


dog = Dog()
dog.sound()
dog.bark()


# Encapsulation

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)
print("Balance:", account.get_balance())


# Polymorphism

class Cat:

    def sound(self):
        print("Meow")


class Cow:

    def sound(self):
        print("Moo")


for animal in [Cat(), Cow()]:
    animal.sound()