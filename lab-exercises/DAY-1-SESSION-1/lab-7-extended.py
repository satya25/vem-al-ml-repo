"""
File: lab-7-extended.py
Description: Advanced Lab Exercise - OOP Principles A-Z.
Covers: Constructors, Destructors, Getters/Setters (@property), 
        Abstraction (ABC), Inheritance, and Object Interaction.
Author: AI ALCHEMYHUB
Date: 2026-05-29

This script models an educational institution. It demonstrates how to 
architect complex systems using clean, encapsulated, and extensible 
object-oriented design patterns.
"""

from abc import ABC, abstractmethod

# 1. Abstraction: Abstract Base Class
class Person(ABC):
    def __init__(self, name: str, age: int):
        self._name = name  # Protected member
        self._age = age

    @abstractmethod
    def display_info(self):
        """Forces derived classes to implement this method."""
        pass

    # 2. Getter and Setter using @property
    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative.")
        self._age = value

    def __del__(self):
        """Destructor: Called when object is destroyed."""
        print(f"Cleaning up object: {self._name}")

# 3. Inheritance
class Student(Person):
    def __init__(self, name: str, age: int, student_id: str):
        super().__init__(name, age)
        self.student_id = student_id
        self.enrolled_courses = []

    def display_info(self):
        print(f"Student: {self._name}, ID: {self.student_id}")

    def enroll(self, course: str):
        self.enrolled_courses.append(course)

class Teacher(Person):
    def __init__(self, name: str, age: int, subject: str):
        super().__init__(name, age)
        self.subject = subject

    def display_info(self):
        print(f"Teacher: {self._name}, Subject: {self.subject}")

    # 4. Interaction between objects
    def grade_student(self, student: Student, grade: str):
        print(f"Teacher {self._name} graded {student._name} with {grade}.")


if __name__ == "__main__":
    # Object Creation
    s1 = Student("Ramya", 20, "S101")
    t1 = Teacher("Dr. Srikanth", 45, "AI Fundamentals")

    # Polymorphism: Different implementations of display_info
    s1.display_info()
    t1.display_info()

    # Using Getter/Setter
    s1.age = 21
    print(f"Updated {s1._name}'s age: {s1.age}")

    # Object Interaction
    s1.enroll("Python OOP")
    t1.grade_student(s1, "A+")
    
    