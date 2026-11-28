# Module 06 - Object-Oriented Programming (OOP)

## 1. Introduction to Object-Oriented Programming

Object-Oriented Programming (OOP) is a programming approach that organizes code around objects and classes.

A class can be considered a blueprint for creating objects.

For example, a Car class represents the general structure of a car, while individual cars are instances of that class.

### Class and Object

- Class: A blueprint that defines attributes and methods.
- Object: An individual instance of a class.
- Attribute: A variable associated with a class or object.
- Method: A function defined inside a class.

## 2. Basic Class Definition

A class is defined using the class keyword.

```python
class Student:
    pass
```

An object can be created from the class:

```python
student1 = Student()
```

A single class can be used to create multiple independent objects.

## 3. The __init__ Method

The __init__ method is automatically called when a new object is created.

It is commonly referred to as the constructor method, although its specific responsibility is initializing an already created object.

It initializes the attributes of an object.

```python
class Student:

    def __init__(self, name, department, gpa):
        self.name = name
        self.department = department
        self.gpa = gpa
```

Each object can have different attribute values.

```python
student1 = Student("Zeynep", "Computer Engineering", 3.45)
student2 = Student("Kerem", "Data Science", 3.10)
```

## 4. Understanding self

The self parameter represents the current instance of a class.

It allows methods to access and modify the attributes of a particular object.

```python
self.name = name
```

In this statement:

- name is the parameter received by the method.
- self.name is an attribute belonging to the current object.

When the following method is called:

```python
student1.show_info()
```

Python automatically passes student1 as the self argument.

This is equivalent to:

```python
Student.show_info(student1)
```

## 5. Instance Methods

An instance method is a function defined inside a class that works with a specific object.

The first parameter is conventionally named self.

```python
class Employee:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        return f"Name: {self.name}, Age: {self.age}"
```

Each object uses its own attribute values when calling the method.

## 6. Default Constructor Parameters

The __init__ method can accept default parameter values.

```python
class Employee:

    def __init__(self, name="Not provided", age=0):
        self.name = name
        self.age = age
```

Default values are used when the corresponding arguments are not provided.

```python
employee1 = Employee(age=20)
employee2 = Employee(name="Ali")
```

Keyword arguments allow specific parameters to be provided independently.

## 7. Class Variables and Instance Variables

### Class Variables

Class variables are defined directly inside a class, outside its methods.

They are shared through the class by its instances unless an instance defines its own attribute with the same name.

```python
class Employee:

    raise_rate = 1.1
```

### Instance Variables

Instance variables belong to individual objects.

They are usually initialized using self inside the __init__ method.

```python
class Employee:

    raise_rate = 1.1

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
```

### Comparison

| Class Variables | Instance Variables |
|-----------------|--------------------|
| Defined at class level | Defined for individual objects |
| Shared through the class | Specific to each object |
| Accessed through class or object | Usually accessed through an object |
| Example: raise_rate | Example: name, salary |

## 8. The __dict__ Attribute

The __dict__ attribute provides information about attributes stored directly in a class or object.

```python
print(Employee.__dict__)
print(employee1.__dict__)
```

The class namespace contains class variables and method definitions.

The instance dictionary contains attributes assigned directly to that instance.

Inherited or class-level attributes are not automatically copied into the instance dictionary.

## 9. Modifying Class Variables

A class variable can be modified directly through the class.

```python
Employee.raise_rate = 1.2
```

This affects instances that have not defined their own attribute with the same name.

## 10. Instance Attribute Shadowing

Assigning a value through an instance creates or modifies an instance attribute.

```python
employee1.raise_rate = 1.3
```

This does not change the original class variable.

The instance attribute shadows the class variable.

For example:

```python
print(Employee.raise_rate)
print(employee1.raise_rate)
print(employee2.raise_rate)
```

If the class raise rate is 1.1 and employee1 has its own raise rate of 1.3, the results are:

- Employee: 1.1
- employee1: 1.3
- employee2: 1.1

## 11. Counting Created Objects

Class variables can track information shared by all objects.

For example, the total number of employees created from a class can be counted.

```python
class Employee:

    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

        Employee.employee_count += 1
```

Every time a new object is created, employee_count increases.

## 12. Types of Methods

Python classes provide three common method types:

- Instance methods
- Class methods
- Static methods

### Instance Methods

Instance methods receive self as their first parameter.

They work with individual object attributes.

```python
def show_info(self):
    return self.name
```

### Class Methods

Class methods are defined using the @classmethod decorator.

They receive cls, which represents the class itself.

```python
@classmethod
def get_count(cls):
    return cls.person_count
```

Class methods are commonly used to:

- Access class variables.
- Modify class-level information.
- Create alternative constructors.
- Create objects using different input formats.

### Alternative Constructors

A class method can create objects from formatted strings.

```python
@classmethod
def from_string(cls, text):
    name, age = text.split("-")
    return cls(name, age)
```

Example:

```python
person = Person.from_string("Ahmet-40")
```

The method separates the string into individual values and creates a new object.

### Static Methods

Static methods are defined using the @staticmethod decorator.

They do not automatically receive self or cls.

They are useful for helper operations related to a class.

```python
@staticmethod
def calculate_birth_year(person):
    return date.today().year - person.age
```

This example estimates a person's birth year using their age.

The exact birth year may depend on whether the person's birthday has already occurred.

### Method Comparison

| Method Type | Decorator | First Parameter |
|-------------|-----------|-----------------|
| Instance Method | None | self |
| Class Method | @classmethod | cls |
| Static Method | @staticmethod | No automatic parameter |

## 13. Inheritance

Inheritance allows a new class to reuse the attributes and methods of an existing class.

The existing class is called the parent class or superclass.

The new class is called the child class or subclass.

```python
class Employee:
    pass

class Developer(Employee):
    pass
```

The Developer class inherits from Employee.

Inheritance helps reduce code duplication and supports code reuse.

## 14. Overriding Class Variables

A subclass can define its own class variable with the same name as an inherited class variable.

```python
class Employee:
    raise_rate = 1.1

class Developer(Employee):
    raise_rate = 1.2
```

Developer objects use the subclass value, while Employee objects use the parent class value.

## 15. Method Overriding

Method overriding occurs when a subclass defines a method with the same name as a method inherited from its parent class.

```python
class Employee:

    def show_info(self):
        return "I am an employee."

class Developer(Employee):

    def show_info(self):
        return "I am a developer."
```

The subclass can provide its own implementation of an inherited method.

## 16. Extending a Child Class

A subclass can introduce additional attributes and methods.

For example, a Developer class may contain a programming_language attribute that does not exist in the Employee class.

```python
class Developer(Employee):

    def __init__(self, name, surname, salary, programming_language):
        self.name = name
        self.surname = surname
        self.salary = salary
        self.programming_language = programming_language
```

However, manually repeating the parent initialization creates unnecessary code duplication.

## 17. The super() Function

The super() function provides access to methods from the inheritance hierarchy.

In simple inheritance, it is commonly used to call the parent class constructor.

```python
class Developer(Employee):

    def __init__(self, name, surname, salary, programming_language):
        super().__init__(name, surname, salary)

        self.programming_language = programming_language
```

This allows the parent class to initialize shared attributes while the child class initializes its additional attributes.

### Benefits of super()

- Reduces code duplication.
- Improves maintainability.
- Reuses parent class functionality.
- Simplifies subclass constructors.

## 18. Mini Project - Digital Library Book Card

### Scenario

Create a Book class for a digital library application.

Each book has its own information and borrowing status.

### Attributes

- title: Book title.
- author: Author name.
- page_count: Number of pages.
- is_borrowed: Indicates whether the book is currently borrowed.

The default borrowing status is False.

### Methods

#### borrow()

- Checks whether the book is available.
- Changes is_borrowed to True if the book is available.
- Returns a warning if the book is already borrowed.

#### return_book()

- Checks whether the book is currently borrowed.
- Changes is_borrowed to False when the book is returned.
- Returns an informational message if the book is already available.

#### show_status()

Displays the following information:

- Book title
- Author
- Page count
- Current availability status

### Concepts Practiced

- Classes and objects
- Constructors
- Instance variables
- Instance methods
- Boolean values
- Conditional statements
- Default parameters
- State management
- Formatted strings

The complete project is available in:

`../mini_projects/digital_library_book_card/`

## Key Takeaways

- Classes define the structure and behavior of objects.
- Objects are instances of classes.
- The __init__ method initializes object attributes.
- self represents the current instance.
- Class variables are shared through the class.
- Instance variables belong to individual objects.
- Class methods receive cls.
- Static methods do not automatically receive self or cls.
- Inheritance allows classes to reuse existing functionality.
- Method overriding allows subclasses to customize inherited behavior.
- super() helps reuse parent class methods and reduce code duplication.
- Object-oriented programming helps organize code into reusable and maintainable components.
