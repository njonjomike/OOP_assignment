# polymorphism.py

class Animal:
    def move(self):
        pass  # Abstract method

class Dog(Animal):
    def move(self):
        print("The dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("The bird is flying 🐦")

class Fish(Animal):
    def move(self):
        print("The fish is swimming 🐠")


# Create objects
animals = [Dog(), Bird(), Fish()]

# Demonstrate polymorphism
for animal in animals:
    animal.move()
