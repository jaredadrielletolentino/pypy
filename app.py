# import math
# # Variables
# students_count = 1000
# rating = 4.99
# is_published = True
# course = "python programming"
# # Escape Sequences
# # \"
# # \'
# # \\ - if you want to use \
# # \n - short for a new line
# # course = "Python \"Programming"
# # len is the length of a string
# print(len(course))
# print(course[0])
# # Print the last letter of course which is "g"
# print(course[-1])
# # Print the first 3 characters
# print(course[0:3])
# # Print the course variable
# print(course[0:])
# # Print the first 3 characters
# print(course[:3])
# # Print the course variable
# print(course[:])

# first = "John"
# last = "Doe"
# # Used concatenation to print the full name
# # full = first + " " + last
# full = f"{first} {last}"
# full = f"{len(first)} {len(last)}"
# print(full)
# # To Uppercase the string
# print(course.upper())
# # To Lowercase the string
# print(course.lower())
# # To Capitalize the first letter of the String
# print(course.title())
# # Remove the extra spaces in a string
# # lstrip to remove the space in left
# # rstrip to remove the space in right
# print(course.strip())
# # To find index of pro
# print(course.find("pro"))
# # To replace a character
# print(course.replace("p", "j"))
# # Check if you have pro in a string
# print("pro" in course)
# # If a string does not have the character
# print("swift" not in course)

# # Numbers
# x = 1
# x = 1.1
# # a + bi
# x = 1 + 2j
# print(10 + 3)
# print(10 - 3)
# print(10 * 3)
# print(10 / 3)
# print(10 // 3)
# # Modulus which is the remainder of a division
# print(10 % 3)
# # Exponent which is less left to the power of right
# print(10 ** 3)

# x = 10
# x = x + 3
# x += 3

# # Working with numbers
# # Rounding a number
# print(round(2.9))
# # abs which returns the absolute value of a number
# print(abs(-2.9))

# print(math.ceil(2.2))

# # Input type conversion
# # input of a user
# # x = input("x: ")
# # To pass an object as an argument and it returns its type
# # print(type(x))
# # y = int(x) + 1
# # print(f"x: {x}, y: {y}")
# # y = x + 1

# # int(x)
# # float(x)
# # # bool short for boolean
# # bool(x)
# # # str short for string
# # str(x)

# # Falsy values
# # ""
# # 0
# # None
# # Result: PPL
# fruit = "Äpple"
# print(fruit[1:-1])

# Conditional Statements
# temperature = float(input("temp: "))
# if temperature > 30:
#     print("It's warm")
#     print("Drink water")
# elif temperature > 20:
#     print("It's nice")
# else:
#     print("It's cold")
# print("Done")

# age = int(input("age: "))
# message = "Eligible" if age >= 18 else "Not eligible"
# print(message)

# and
# or
# not

# high_income = float(input("income: "))
# good_credit = input("good credit(yes/no): ").strip().lower() == "yes"
# student = input("student(yes/no): ").strip().lower() == "yes"

# if high_income >= 1000 and good_credit and not student:
#     print("Eligible")
# else:
#     print("Not eligible")

# Chaining comparison operators
# age should be between 18 and 65
# age = 22
# if 18 <= age < 65:
#     print("Eligible")

# Loop
# range(value) to repeat based on the value inside
# attempts = int(input("How many attempts?: "))
# successful = False
# for number in range(attempts):
#     print("Attempt")
#     if number == 2:
#         successful = True
#     if successful:
#         print("Successful")
#         break
# else:
#     print("Attempted 3 times and failed")

# Nested Loop
# x_attempts = int(input("How many attempts for x?: "))
# y_attempts = int(input("How many attempts for y?: "))
# for x in range(x_attempts):
#     for y in range(y_attempts):
#         print(f"({x}, {y})")

# print(type(5))
# Complex type range (Object)
# print(type(range(5)))
# Iterable
# for x in "Python":
#     print(x)
# for x in [1, 2, 3, 4]:
#     print(x)

# While Loop
# number = int(input("num: "))
# while number > 0:
#     print(number)
#     number //= 2

# command = ""
# while command.lower() != "quit":
#     command = input(">")
#     print("ECHO", command)

# while True:
#     command = input(">")
#     print("ECHO", command)
#     if command.lower() == "quit":
#         break

# even_count = 0
# for num in range(1, 10):
#     if num % 2 == 0:
#         even_count += 1
#         print(num)

# print(f"We have {even_count} even numbers")

# functions
# def short for define
# Parameter is the input that you define for your function
# first_name = input("First Name: ")
# last_name = input("Last Name: ")


# def greet(first_name, last_name):
#     print(f"Hi {first_name} {last_name}")
#     print("Welcome aboard")


# argument is the actual value for a given parameter
# greet(first_name, last_name)

def greet(name):
    print(f"Hi {name}")


# 1 - Perform a task
# 2 - Return a value
# name = input("Name: ")


# def get_greeting(name):
#     return f"Hi {name}"


# message = get_greeting(name)
# with open("content.txt", "w") as file:
#     file.write(message)

# print("Message saved to content.txt")

# def increment(number, by=1):
#     return number + by


# print(increment(2))

def multiply(*numbers):
    # return x * y
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5))
