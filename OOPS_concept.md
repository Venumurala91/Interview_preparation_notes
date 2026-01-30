# Object-Oriented Programming (OOP) Concepts

## Table of Contents
- [Basic Class Structure](#basic-class-structure)
- [Inheritance](#inheritance)
- [Static Methods](#static-methods)
- [Class Methods](#class-methods)
- [Encapsulation and Properties](#encapsulation-and-properties)
- [Polymorphism](#polymorphism)

---

## Basic Class Structure

### Simple Class with `__str__` Method

```python
class Test:
    def __init__(self, name, mobile_no):
        self.name = name
        self.mobile_no = mobile_no

    def __str__(self):
        return f"Name: {self.name}, Mobile: {self.mobile_no}"


ob1 = Test("Venu", "9121700958")
print(ob1)
```

---

## Inheritance

### Parent Class Example

```python
class Vehicle:
    
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        
    def __str__(self):
        return f"Brand: {self.brand}, Model: {self.model}, Price: {self.price}"
        
    def start(self):
        print("Vehicle is starting")
        

# Parent object
vehi_obj = Vehicle("TATA", "Nexon", 25000)
print(vehi_obj)
vehi_obj.start()
```

### Child Class with Inheritance

```python
class Car(Vehicle):
    
    def __init__(self, brand, model, price, fuel_type):
        super().__init__(brand, model, price)
        self.fuel_type = fuel_type

    def start(self):
        print(f"{self.brand} {self.model} is starting with {self.fuel_type}")


# Child object
car_obj = Car("TATA", "Harrier", 35000, "Diesel")
print(car_obj)
car_obj.start()
```
What is the super keyword in Python?

super() is used to call methods or constructors of a parent (super) class from a child (sub) class.

### Simple Inheritance Example

```python
class testing_parent(Test):
    
    def calling_name(self):
        print(self.name)
        

ob2 = testing_parent("adas", "234234")
```

### Benefits of Using `super()` ✅

- Reuses parent constructor and methods
- Clean and maintainable code
- Supports method resolution order (MRO)

---

## Static Methods

### What is `@staticmethod`?

A static method doesn't access instance (`self`) or class (`cls`) variables. It's a utility function that belongs to the class namespace.

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

print(MathUtils.add(5, 3))  # 8
```

### When to Use `@staticmethod`

✅ When logic is related to the class  
✅ When you don't need instance or class variables  
✅ Utility/helper functions

**Interview One-Liner:**  
> Use `@staticmethod` when a method does not access class or instance data.

---

## Class Methods

### What is `@classmethod`?

A class method receives the class (`cls`) as the first parameter and can modify class-level variables.

```python
class Vehicle:
    wheels = 4

    def __init__(self, brand):
        self.brand = brand

    @classmethod
    def change_wheels(cls, count):
        cls.wheels = count

Vehicle.change_wheels(6)
print(Vehicle.wheels)  # 6
```

**Interview One-Liner:**  
> Use `@classmethod` when a method needs to modify or access class variables.

---

## Encapsulation and Properties

### Without Encapsulation (Public Variable)

```python
class Person:
    def __init__(self, age):
        self.age = age   # public variable


p = Person(25)
print("Initial age:", p.age)

# Setting invalid value
p.age = -10   # ❌ allowed
print("After setting invalid age:", p.age)
```

### With Encapsulation (Using `@property`)

```python
class Person:
    def __init__(self, age):
        self._age = age   # protected variable

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            print("Invalid age! Age cannot be negative.")
            return
        self._age = value


p = Person(25)
print("Initial age:", p.age)

# Valid update
p.age = 30
print("After valid update:", p.age)

# Invalid update
p.age = -10   # ❌ blocked
print("After invalid update attempt:", p.age)
```

---

## Polymorphism

### What is Polymorphism? (1-line definition)

**Polymorphism means "one interface, many behaviors".**  
The same method name behaves differently for different objects.

### Example: Method Overriding

```python
class Vehicle:
    def start(self):
        print("Vehicle is starting")


class Car(Vehicle):
    def start(self):
        print("Car is starting with engine")


class Bike(Vehicle):
    def start(self):
        print("Bike is starting with kick")


# Polymorphism in action
vehicles = [Car(), Bike(), Vehicle()]

for v in vehicles:
    v.start()
```

**Output:**
```
Car is starting with engine
Bike is starting with kick
Vehicle is starting
```

---

## Summary

| Concept           | Key Point                                                                     |
| ----------------- | ----------------------------------------------------------------------------- |
| **Inheritance**   | Child class inherits from parent using `super()`                              |
| **Static Method** | Use `@staticmethod` for utility functions that don't need instance/class data |
| **Class Method**  | Use `@classmethod` to modify class-level variables                            |
| **Encapsulation** | Use `@property` to control access and validation                              |
| **Polymorphism**  | Same method name, different behaviors across classes                          |
