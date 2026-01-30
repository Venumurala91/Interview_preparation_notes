# Object-Oriented Programming (OOP) Concepts

## Table of Contents
- [Basic Class Structure](#basic-class-structure)
- [Class vs Instance Variables](#class-vs-instance-variables)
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

## Class vs Instance Variables

### Instance Variables
- **Definition**: Variables defined inside `__init__` using `self`.
- **Scope**: Unique to each object instance.
- **Use Case**: Storing data specific to an object (e.g., `name`, `age`).

### Static (Class) Variables
- **Definition**: Variables defined directly inside the class body.
- **Scope**: Shared among **all** instances of the class.
- **Use Case**: Storing class-level data shared by all objects (e.g., `company_name`, `configuration`).

```python
class Employee:
    company_name = "Tech Corp"  # Static/Class Variable (Shared)

    def __init__(self, name):
        self.name = name        # Instance Variable (Unique)

e1 = Employee("Alice")
e2 = Employee("Bob")

print(e1.company_name)  # Tech Corp
print(e2.company_name)  # Tech Corp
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

### What is the `super()` keyword?
`super()` is used to call methods or constructors of a parent (super) class from a child (sub) class. It allows you to reuse parent logic and supports Method Resolution Order (MRO).

### Benefits of Using `super()` ✅
- Reuses parent constructor and methods
- Clean and maintainable code
- Supports method resolution order (MRO)

---

## Static Methods

### What is `@staticmethod`?
- **Definition**: A method bound to the class but does **not** assume access to `self` (instance) or `cls` (class).
- **Use Case**: Utility functions that perform a task in isolation. Logic belongs to the class but doesn't modify state.

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

print(MathUtils.add(5, 3))  # 8
```

✅ **When to use**: Information is self-contained and doesn't depend on the object state.

---

## Class Methods

### What is `@classmethod`?
- **Definition**: A method that receives the class (`cls`) as the first argument instead of the instance.
- **Use Case**: Accessing or modifying **class state** (static variables) or acting as alternative constructors.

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

✅ **When to use**: You need to modify a static variable or create a factory method.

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

| Concept               | Key characteristics                                     |
| --------------------- | ------------------------------------------------------- |
| **Instance Variable** | Unique to object, defined in `self`.                    |
| **Static Variable**   | Shared by all instances, defined in class body.         |
| **Static Method**     | `@staticmethod`. Utility, no access to `cls` or `self`. |
| **Class Method**      | `@classmethod`. Access/modify class state (`cls`).      |
| **Inheritance**       | reuse logic using `super()`.                            |
| **Encapsulation**     | Control access using `@property`.                       |
| **Polymorphism**      | Same interface, different behavior.                     |
