#Hello World
print("Hello, World!")

# Variables and Data Types
name = "Alice" # String variable
age = 30      # Integer variable
height = 5.5  # Float variable
is_student = False # Boolean variable
print(f"Name: {name}, Age: {age}, Height: {height}, Is Student: {is_student}")
# Control Structures
if age > 18:
    print(f"{name} is an adult.")
else:
    print(f"{name} is a minor.")
for i in range(5):
    print(f"Iteration {i}")
# Functions
def greet(person):
    return f"Hello, {person}!"
print(greet(name))
# Lists and Dictionaries
fruits = ["apple", "banana", "cherry"]
print("Fruits:", fruits)
person_info = {"name": name, "age": age, "height": height}
print("Person Info:", person_info)
# Classes and Objects
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."
alice = Person(name, age)
print(alice.introduce())
# Exception Handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
# File I/O
with open("sample.txt", "w") as file:
    file.write("This is a sample file.\n")
with open("sample.txt", "r") as file:
    content = file.read()
    print("File Content:", content)
# Modules and Libraries
import math
print("Square root of 16 is:", math.sqrt(16))
import random
print("Random number between 1 and 10:", random.randint(1, 10))
# List Comprehensions
squares = [x**2 for x in range(10)]
print("Squares from 0 to 9:", squares)
# Lambda Functions
add = lambda x, y: x + y
print("Sum of 5 and 3 is:", add(5, 3))
# Generators
def countdown(n):
    while n > 0:
        yield n
        n -= 1
for number in countdown(5):
    print("Countdown:", number)
# Decorators
def decorator_function(original_function):
    def wrapper_function(*args, **kwargs):
        print("Wrapper executed before", original_function.__name__)
        return original_function(*args, **kwargs)
    return wrapper_function
@decorator_function
def display():
    print("Display function executed.")
display()
# Recursion
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
print("Factorial of 5 is:", factorial(5))
# Date and Time
import datetime
now = datetime.datetime.now()
print("Current date and time:", now)
# Regular Expressions
import re
pattern = r'\bfoo\b'
text = "foo bar baz foo"
matches = re.findall(pattern, text)
print("Matches found:", matches)
# Networking
import socket
hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
print("Hostname:", hostname)
print("IP Address:", ip_address)
# Multithreading
import threading
def print_numbers():
    for i in range(5):
        print("Number:", i)
thread = threading.Thread(target=print_numbers)
thread.start()
thread.join()
print("Thread finished execution.")
# JSON Handling
import json
data = {"name": "Alice", "age": 30}
json_data = json.dumps(data)
print("JSON Data:", json_data)
parsed_data = json.loads(json_data)
print("Parsed Data:", parsed_data)
# Command-Line Arguments
import sys
print("Command-Line Arguments:", sys.argv)
# Virtual Environments
# (This section is a comment as it involves terminal commands)
# To create a virtual environment, run the following command in the terminal:
# python -m venv myenv
# To activate the virtual environment:
# On Windows: myenv\Scripts\activate
# On macOS/Linux: source myenv/bin/activate
# To deactivate the virtual environment, simply run:
# deactivate
# Web Scraping
import requests
from bs4 import BeautifulSoup
response = requests.get("https://www.example.com")
soup = BeautifulSoup(response.text, 'html.parser')
print("Page Title:", soup.title.string)
# Data Analysis with Pandas
import pandas as pd
data = {'Name': ['Alice', 'Bob', 'Charlie'], 'Age': [30, 25, 35]}
df = pd.DataFrame(data)
print("DataFrame:\n", df)
# Plotting with Matplotlib
import matplotlib.pyplot as plt
plt.plot([1, 2, 3, 4], [1, 4
, 9, 16])
plt.ylabel('Squares')
plt.xlabel('Numbers')
plt.title('Number Squares')
plt.show()
# Machine Learning with Scikit-Learn
from sklearn.linear_model import LinearRegression
import numpy as np
X = np.array([[1], [2], [3], [4]])
y = np.array([1, 4, 9, 16])
model = LinearRegression()
model.fit(X, y)
predictions = model.predict(X)
print("Predictions:", predictions)
# GUI Development with Tkinter
import tkinter as tk
def on_button_click():
    label.config(text="Button Clicked!")
root = tk.Tk()
root.title("Simple GUI")
label = tk.Label(root, text="Hello, Tkinter!")
label.pack()
button = tk.Button(root, text="Click Me", command=on_button_click)
button.pack()
root.mainloop()
# Testing with unittest
import unittest
class TestMathOperations(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(2 + 3, 5)

    def test_subtraction(self):
        self.assertEqual(5 - 2, 3)
if __name__ == '__main__':
    unittest.main()
# Logging
import logging
logging.basicConfig(level=logging.INFO)
logging.info("This is an info message.")

logging.error("This is an error message.")
# Database Interaction with SQLite
import sqlite3
connection = sqlite3.connect(':memory:')
cursor = connection.cursor()
cursor.execute('CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)')
cursor.execute('INSERT INTO users (name) VALUES (?)', ('Alice',))
connection.commit()
cursor.execute('SELECT * FROM users')
rows = cursor.fetchall()
print("Database Rows:", rows)
connection.close()
# Date and Time
import datetime
now = datetime.datetime.now()
print("Current date and time:", now)
# Regular Expressions
import re
pattern = r'\bfoo\b'
text = "foo bar baz foo"
matches = re.findall(pattern, text)
print("Matches found:", matches)
# Networking






