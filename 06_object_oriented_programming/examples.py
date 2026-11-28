# Module 06 - Object-Oriented Programming (OOP)


# %% 1. Basic Class Definition, __init__ and self

class Student:

    # Class attribute shared by students.

    school = "Istanbul Technology Academy"

    def __init__(self, name, department, gpa):

        # Instance attributes.

        self.name = name
        self.department = department
        self.gpa = gpa

    def summary(self):

        return (
            f"{self.name} | "
            f"{self.department} | "
            f"GPA: {self.gpa:.2f}"
        )


# Create two Student objects.

student1 = Student("Zeynep", "Computer Engineering", 3.45)
student2 = Student("Kerem", "Data Science", 3.10)

print(student1.summary())
print(student2.school)


# %% 2. Understanding the Constructor

class Employee:

    def __init__(self, name, surname, age):

        print("The __init__ method is running.")

        self.name = name
        self.surname = surname
        self.age = age


employee1 = Employee("Ali", "Veli", 20)

print(employee1.name, employee1.surname, employee1.age)


# %% 3. Instance Methods

class Employee:

    def __init__(self, name, surname, age):

        self.name = name
        self.surname = surname
        self.age = age

    def show_info(self):

        print(
            f"Name: {self.name} "
            f"Surname: {self.surname} "
            f"Age: {self.age}"
        )


employee1 = Employee("Ali", "Veli", 20)
employee2 = Employee("Ahmet", "Mehmet", 25)

print(employee1.name, employee1.surname, employee1.age)
print(employee2.name, employee2.surname, employee2.age)

employee1.show_info()
employee2.show_info()


# %% 4. Default Constructor Parameters

class Employee:

    def __init__(
        self,
        name="Not provided",
        surname="Not provided",
        age=0
    ):

        self.name = name
        self.surname = surname
        self.age = age

    def show_info(self):

        print(
            f"Name: {self.name} "
            f"Surname: {self.surname} "
            f"Age: {self.age}"
        )


# Only the age argument is provided.

employee1 = Employee(age=20)

employee1.show_info()

# Only the surname argument is provided.

employee2 = Employee(surname="Mehmet")

employee2.show_info()


# %% 5. Class Variables and Instance Variables

class Employee:

    # Class variable.

    raise_rate = 1.1

    def __init__(self, name, salary):

        # Instance variables.

        self.name = name
        self.salary = salary


employee1 = Employee("Ali", 5000)
employee2 = Employee("Ahmet", 6000)

# Display the class namespace.

print(Employee.__dict__)

# Display the instance attributes.

print(employee1.__dict__)


# %% 6. Modifying a Class Variable

class Employee:

    raise_rate = 1.1

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary


employee1 = Employee("Ali", 5000)
employee2 = Employee("Ahmet", 6000)

# Modify the class variable.

Employee.raise_rate = 1.2

print(Employee.raise_rate)
print(employee1.raise_rate)
print(employee2.raise_rate)


# %% 7. Instance Attribute Shadowing

class Employee:

    raise_rate = 1.1

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary


employee1 = Employee("Ali", 5000)
employee2 = Employee("Ahmet", 6000)

# Create an instance-specific raise rate.

employee1.raise_rate = 1.2

print(Employee.raise_rate)   # 1.1
print(employee1.raise_rate)  # 1.2
print(employee2.raise_rate)  # 1.1

# Inspect the class and instance namespaces.

print(Employee.__dict__)
print(employee1.__dict__)
print(employee2.__dict__)


# %% 8. Counting Created Objects

class Employee:

    employee_count = 0

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary

        # Increase the shared employee counter.

        Employee.employee_count += 1


print(Employee.employee_count)  # 0

employee1 = Employee("Ali", 5000)

print(Employee.employee_count)  # 1

employee2 = Employee("Ahmet", 6000)

print(Employee.employee_count)  # 2


# %% 9. Instance Method Example

class Person:

    raise_rate = 1.1
    person_count = 0

    def __init__(self, name, age):

        self.name = name
        self.age = age

        Person.person_count += 1

    def show_info(self):

        return f"Name: {self.name}, Age: {self.age}"


person1 = Person("Ali", 20)
person2 = Person("Veli", 30)

print(person1.show_info())


# %% 10. Instance, Class and Static Methods

from datetime import date


class Person:

    raise_rate = 1.1
    person_count = 0

    def __init__(self, name, age):

        self.name = name
        self.age = int(age)

        Person.person_count += 1

    # Instance method.

    def show_info(self):

        return f"Name: {self.name}, Age: {self.age}"

    # Class method.

    @classmethod
    def get_person_count(cls):

        return cls.person_count

    # Alternative constructor.

    @classmethod
    def from_string(cls, text):

        name, age = text.split("-")

        return cls(name, age)

    # Static method.

    @staticmethod
    def calculate_birth_year(person):

        return date.today().year - person.age


person1 = Person("Ali", 20)
person2 = Person("Veli", 30)

print(person1.show_info())
print(Person.get_person_count())

# Create an object from a formatted string.

person3 = Person.from_string("Ahmet-40")

print(person3.show_info())
print(Person.get_person_count())

# Estimate the birth year.

print(
    "Estimated birth year:",
    Person.calculate_birth_year(person1)
)


# %% 11. Basic Inheritance

class Employee:

    def __init__(self, name, surname, salary):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"


employee1 = Employee("Ali", "Çalışkan", 5000)
employee2 = Employee("Veli", "Uzun", 6000)


# Developer inherits from Employee.

class Developer(Employee):

    pass


developer1 = Developer("Ayşe", "Yaldız", 7008)
developer2 = Developer("Fatma", "Ay", 8800)

# Access an inherited attribute.

print(developer2.email)


# %% 12. Overriding Class Variables

class Employee:

    raise_rate = 1.1

    def __init__(self, name, surname, salary):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"


class Developer(Employee):

    # Subclass-specific class variable.

    raise_rate = 1.2


employee1 = Employee("Ali", "Çalışkan", 5000)
employee2 = Employee("Veli", "Uzun", 6090)

developer1 = Developer("Ayşe", "Yaldız", 7000)
developer2 = Developer("Fatma", "Ay", 8000)

print(employee2.raise_rate)   # 1.1
print(developer1.raise_rate)  # 1.2


# %% 13. Method Overriding

class Employee:

    raise_rate = 1.1

    def __init__(self, name, surname, salary):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"

    def show_info(self):

        return (
            f"Name: {self.name} "
            f"Surname: {self.surname} "
            f"Salary: {self.salary} "
            f"Email: {self.email}"
        )


class Developer(Employee):

    raise_rate = 1.2

    # Override the inherited method.

    def show_info(self):

        return "I am a software developer."


employee1 = Employee("Ali", "Çalışkan", 5000)
employee2 = Employee("Veli", "Uzun", 6090)

developer1 = Developer("Ayşe", "Yaldız", 7000)
developer2 = Developer("Fatma", "Ay", 8000)

print(employee2.raise_rate)
print(developer1.raise_rate)

print(employee1.show_info())
print(developer1.show_info())


# %% 14. Extending a Child Class

class Employee:

    raise_rate = 1.1

    def __init__(self, name, surname, salary):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"

    def show_info(self):

        return (
            f"Name: {self.name} "
            f"Surname: {self.surname} "
            f"Salary: {self.salary} "
            f"Email: {self.email}"
        )


class Developer(Employee):

    raise_rate = 1.2

    # Initialize inherited attributes manually.

    def __init__(
        self,
        name,
        surname,
        salary,
        programming_language
    ):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"

        self.programming_language = programming_language

    def show_info(self):

        return (
            "Name: {} Surname: {} Salary: {} "
            "Email: {} Language: {}"
        ).format(
            self.name,
            self.surname,
            self.salary,
            self.email,
            self.programming_language
        )


employee1 = Employee("Ali", "Çalışkan", 5000)
employee2 = Employee("Veli", "Uzun", 6090)

developer1 = Developer("Ayşe", "Yaldız", 7000, "Python")
developer2 = Developer("Fatma", "Ay", 8000, "Java")

print(employee2.raise_rate)
print(developer1.raise_rate)

print(employee1.show_info())
print(developer1.show_info())


# %% 15. Using super()

class Employee:

    raise_rate = 1.1

    def __init__(self, name, surname, salary):

        self.name = name
        self.surname = surname
        self.salary = salary

        self.email = name + surname + "@company.com"

    def show_info(self):

        return (
            f"Name: {self.name} "
            f"Surname: {self.surname} "
            f"Salary: {self.salary} "
            f"Email: {self.email}"
        )


class Developer(Employee):

    raise_rate = 1.2

    def __init__(
        self,
        name,
        surname,
        salary,
        programming_language
    ):

        # Reuse the parent class constructor.

        super().__init__(name, surname, salary)

        # Initialize the subclass-specific attribute.

        self.programming_language = programming_language

    # Override the inherited method.

    def show_info(self):

        return (
            "Name: {} Surname: {} Salary: {} "
            "Email: {} Language: {}"
        ).format(
            self.name,
            self.surname,
            self.salary,
            self.email,
            self.programming_language
        )

    # Subclass-specific instance method.

    def show_language(self):

        return f"Programming language: {self.programming_language}"


employee1 = Employee("Ali", "Çalışkan", 5000)
employee2 = Employee("Veli", "Uzun", 6090)

developer1 = Developer("Ayşe", "Yaldız", 7000, "Python")
developer2 = Developer("Fatma", "Ay", 8000, "Java")

print(employee2.raise_rate)
print(developer1.raise_rate)

print(employee1.show_info())
print(developer1.show_info())

print(developer1.show_language())
