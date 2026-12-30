""" 
Functions in Python 

A function in Python is a reusable block of organized, indented code used to perform a single, focused action. 
Instead of writing the same code repeatedly, you pack the logic into a function and "call" it whenever needed, 
which makes your programs more modular, readable, and easier to maintain.

Syntax : 

def function_name(parameters):
    # function_body
    # optional return statement

---------------------------
Function with No Parameter and No Return Statement

def helloWorld():
    print("Hello World")

helloWorld() # Calling a function
    

---------------------------
Function with Parameters

def licenseChecker(name, age): # Variables in Functions are called Parameters
    print(f"Hello {name}!")
    if age > 18 : 
        print("You are eligible for 4 Wheeler License")
    elif age > 16 :
        print("You are eligible for 2 Wheeler Non Geared License")
    else:
        print("You are not eligible for License")


licenseChecker("Yash", 20) # Whenever you call a function, with Data in Parantheses they are called Arguements

---------------------------



"""

# Task 6 – Personalized Greeting

# Create a function named greetUser(name) that accepts a name as a parameter and prints a personalized greeting.

# Example:
# greetUser("Yash")
# greetUser("Pavan")

# Expected Output:
# Hello Yash! Welcome to Python.
# Hello Pavan! Welcome to Python.


# def greetUser(name):
#     print(f"Hello {name}! Welcome to Python")

# greetUser("Yash")
# greetUser(name = "Pavan")




""" 
Task 7 – Age Eligibility Checker

Create a function named checkAge(name, age) that:
- Prints the person's name.
- If age is 18 or above, prints "You are eligible to vote."
- Otherwise, prints "You are not eligible to vote yet."
Example:
checkAge("Yash", 20)
checkAge("Rahul", 16)
"""

# def checkAge(name, age):
#     print(name)
#     if age >= 18:
#         print("You are eligible to vote.")
#     else:
#         print("You are not eligible to vote yet.")

# checkAge("Yash", 20)
# checkAge("Rahul", 16)



"""
Task 8 – Calculator

Create a function named calculator(a, b) that prints the following operations:
- Addition
- Subtraction
- Multiplication
- Division
Example:
calculator(10, 5)

Expected Output:
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0

Handle division by zero using an if statement.
"""

# def calculator(a, b):
#     print("Addition: ", a+b)
#     print("Subtraction: ", a-b)
#     print("Multiplication: ", a*b)
#     if b != 0:
#         print("Division: ", a/b)
#     else:
#         print("You cannot divide by Zero!")
#     print()

# calculator(10, 5)
# calculator(b=5, a=7)


"""
Task 9 – Multiplication Table Generator

Create a function named table(number) that prints the multiplication table of the number passed as an argument, 
from 1 to 10.

Example:
table(7)
table(12)

The same function should work for different numbers without changing its code.
"""

# def table(n):
#     print("-"*20)
#     for i in range(1, 11):
#         print(f"| {n} * {i} = {n*i}\t|")
#     print("-"*20)

# table(5)
# table(12)

"""
Task 10 – Number Analyzer

Create a function named analyzeNumber(number) that performs the following tasks:
1. Prints whether the number is positive, negative, or zero.
2. Checks whether the number is even or odd.
3. Prints the square of the number.
4. Prints the multiplication table of the number from 1 to 10.
Example:
analyzeNumber(4)

Expected Output:
Number is positive.
Number is even.
Square: 16

Multiplication Table:
4 x 1 = 4
4 x 2 = 8
...
4 x 10 = 40
"""

# def analyzeNumber(n):
#     if n > 0:
#         print(f"Number {n} is Positive")
#     elif n < 0:
#         print(f"Number {n} is Negative")
#     else:
#         print(f"Number {n} is Zero")

#     if n % 2 == 0:
#         print(f"{n} is Even!")
#     else:
#         print(f"{n} is Odd!")

#     print("Square :", n ** 2)

#     table(n)

# analyzeNumber(-52)




"""
Return Statement 

It is used to return any Data to the called function
It ends the function execution when run, it can be used to Return Nothing and Some data as well
"""

# def simpleInterest(P, R, T):
#     SI = (P*R*T)/100
#     return SI


# p = 20000
# r = 7
# t = 3
# interest = simpleInterest(p,r,t)
# print(p)
# print(interest)
# print(interest + p)



# area of Sphere 
# def areaOfSphere(r):
#     return 4 * 3.1415 * r

# print(areaOfSphere(4))
# print(areaOfSphere(6))


# def fact(number):
#     n = 1
#     for i in range(1, number+1):
#         n *= i    
#     return n



# n = int(input("Enter n value : "))
# r = int(input("Enter r value : "))
# n_minus_r = n - r

# combination = fact(n) / (fact(n_minus_r)*fact(r))
# print(combination)



""" 
Syntax

def function_name(parameters):
    # code
    # optional return statement

# Function with No Parameter and No Return Value
def greet():
    print("Hello")

# Function with Parameter and No Return Value
def greet(name):
    print(f"Hello {name}")
    
# Function without Parameter and With Return Value
def getPI():
    return 22/7

# Function With Parameter and With Return Value
def fact(number):
    n = 1
    for i in range(1, number+1):
        n *= i    
    return n
"""


# -------------------------------------------------------------
"""
Default parameters : It's the default value given to the parameters in a function
"""
# -------------------------------------------------------------

# def greet(name = "User"):
#     print(f"Hello {name}")

# greet("Het")
# greet("Rudra")
# greet()


# def studentDetails(rno, name, schoolName = "Royal School"):
#     print(rno, name, schoolName)

# studentDetails(1, "Amit")
# studentDetails(2, "Archi", "Town School")






# Data Type Fixing in Python : 
# It ensures that Parameters only receive valid data type inputs/arguements
# to fix a datatype of a parameter we can use
# parameter_name : data_type

# def studentDetails(rno:int , name:str, schoolName:str = "Royal School"):
    # print(rno, name, schoolName)
# studentDetails(1, "Amit")
# studentDetails("1", "Amit")


# def gstRates(amount:float, rate=12):
#     totalAmount = amount + (amount * rate / 100)

#     print(f"Amoount {amount}")
#     print(f"GST {rate}")
#     print(f"Amount after GST {totalAmount}")

# gstRates(1234, 5)



# Return Statement with Multiple Return Values : 

# def calculator(a:float, b:float):
#     return a+b, a-b, a/b, a*b 

# print(calculator(5,7))
# add, difference, division, multiplication = calculator(5, 7)
# print(add)
# print(difference)
# print(division)
# print(multiplication)


# -------------------------------------------------------------------

# def greet(age, name = "User"):
#     print(name, age)


# Types of Arguement : 
# Positional Arguement
# greet("Name", 18)
# greet(18, "Name")

# Keyword Arguements : 
# greet(name="Pavan", age=18)
# greet(age=18, name="Pavan")


# Arbitrary Arguements 
# 2 Types : Positional | Keyword

# Arbitrary Positional Arguements 
# It accepts Any Number of Positional Arguements as a TUPLE

# print("Hello", "World", "My", "Name", "Is", "Pavan")

# we generally write a single asterisk before naming one parameter
# example : *args, *values, *numbers, *name
# def add(*nums):
#     sum = 0
#     for item in nums:
#         sum += item
#     print(sum)
# add(1, 2)
# add(1, 2, 3)
# add(1, 2, 3, 4,5,6,7,8,9,10,11,12,13,14,15)

# Separate Positive and Negative
# - Create a function separate_numbers(*args) that prints all positive and negative numbers separately.

# def separate_numbers(*args):
#     # Positive numbers loop
#     print("Positive numbers : ", end=" ")
#     for i in args:
#         if i > 0:
#             print(i, end=" ")
#     print()
#     print("Negative numbers : ", end=" ")
#     for i in args:
#         if i < 0:
#             print(i, end=" ")

# separate_numbers(1, -1, 2, 4, 5,-8,-9, 6, 5, -5, 4)

# Find Prime Numbers
# - Create a function find_primes(*args) that displays all prime numbers passed to it.

# def find_primes(*args):
#     for i in args:
#         factor = 0
#         for j in range(1, i+1):
#             if i % j == 0:
#                 factor+=1
#         if factor == 2:
#             print(i, "is a prime")
# find_primes(1,2,3,4,5,6,7,8,9,10, 11)


# Create a function frequency(*args) that counts how many times each number appears.

# def frequency(*nums):
#     appeared = []
#     for num in nums:
#         if num in appeared:
#             continue

#         count = 0
#         for i in nums:
#             if num == i:
#                 count+=1

#         print(f"{num} appeared {count} times")
#         appeared.append(num)

# frequency(1,1,1,1,2,2,2,3,3,3,3,3,4,4,5)

# Arbitrary keyword Arguements
# It helps function to get ANY Number of Arguements from a function call,
# BUT unlike Arbitrary Positional Parameters, it eArbitrary Keyword Parameters
# Get the arguements in Dictionary
# We can write the Parameter that accept these kind of arguements with **
# Parameter : **kwargs, **details, **name..

# def printDetails(**abcd):
#     print(type(abcd))
#     print(abcd)

# printDetails(name = "Naman", age = 18, city = "Ahmedabad")
# printDetails(carName = "Audi", model = 2023, color = "Bluue")


# def registerUser(**details):
#     for key, value in details.items():
#         print(f"Detail Entered : {key} and {value}")

# registerUser(
#     name = "Rahul",
#     email= "rahulshah@gmail.com",
#     number = "+91 9988665533",
#     age = 14,
#     city = "Kolkata",
# )
# registerUser(
#     number = "+91 9988665533",
#     email= "yashvithakkar@gmail.com",
#     name = "Yashvi",
#     city = "Jaipur",
#     age = 18,
#     gender = "Female"
# )




# ------------------------------------------
# Using *args and **kwargs 
# ------------------------------------------

# def invoiceGenerator(*prices, **userDetails):
#     total = 0
#     for i in prices:
#         total += i 

#     print("=================================")
#     print(" | USER DETAILS | ")
#     print("=================================")
#     for key, value in userDetails.items():
#         print(key, value)
#     print("=================================")
#     print("Total Amount \t : ", total)
#     print("=================================")

# invoiceGenerator(
#     100,102.3,105,11,22,1008,1956,
#     location = "Himmatnagar",
#     name = "Param",
#     number = "+91 9499631694",
#     pincode = 383001,
#     branch = "Motipura, Himmatnagar",
#     age = 22
# )




# ------------------------------------------------------------
# Scope of a variable 
# Global Scope, Local Scope/ Block Scope
# ------------------------------------------------------------
# Global variable
# name = "Rahul"

# def printHello():
    # Local Variable
    # global name 
    # name = "neha"
    # print(name)
    # print(globals()['name'])

# print(name)
# printHello()
# print(name)


# That was basic Local and Global scope

"""
Python has 4 Types of Variable scope/Variable lifetime
And a quick way to remember the variable scoping is  : L E G B

    (L)ocal
        |
        V
    (E)nclosing
        |
        V
    (G)lobal
        |
        V
    (B)uilt-IN

"""
# name = "Priya"
# def outer():
#     def inner():
#         print(name)
#     # name = "Rahul"
#     inner()

# outer()


# nonlocal
# def outer():
#     count = 10
#     def inner():
#         nonlocal count
#         count += 10
#         print(count)
#     inner()
#     print(count)

# outer()


# total = 80
# def shopping_cart():
#     total = 0

#     def add_to_cart():
#         nonlocal total 
#         total += 70

#         # global total
#         # print(total)


#     add_to_cart()
#     add_to_cart()
#     add_to_cart()

#     print("Your total is : ", total)

# shopping_cart()








# ----------------------------------------------------------
# account_holder = "Tarang"
# balance = 5000

# def deposit(amount):
#     global balance
#     balance += amount

#     print(f"Your amount {amount} was credited and Balance is {balance}")

# def withdraw(amount):
#     global balance

#     if amount < balance:
#         balance -= amount
#         print(f"Your amount {amount} was deducted and Balance is {balance}")
#     else:
#         print("NOT ENOUGH FUNDS!")



# def show_account():
#     print("This account Belongs to : ", account_holder)
#     print("Your current Balance is : ", balance)


# show_account()
# deposit(700)
# withdraw(18000)
# withdraw(1800)



# 
# name = "Rahul"

# def student():
#     age = 20
#     print(name)
#     print(age)

# student()


# Output?
# x = 100

# def test():
#     x = 200
#     print(x)

# test()

# print(x)



# 
# def display():
#     number = 50

# display()

# print(number)

# name = "Amit"

# def student():
#     name = "Rahul"
#     print(name)

# def teacher():
#     print(name)

# student()
# teacher()


# count = 5

# def update():
#     global count
#     count = count + 10

# update()

# print(count)

# def outer():
#     x = 100
#     def inner():
#         x = 200
#         print(x)
#     inner()
#     print(x)
# outer()


# x = 10

# def outer():
#     x = 20

#     def inner():
#         global x
#         x = x + 5

#         nonlocal y
#         y = 100

#         print("Inner:", x, y)

#     y = 30

#     inner()

#     print("Outer:", x, y)

# outer()

# print("Global:", x)


# def outer():
#     x = 10 # modify
#     def inner():
#         nonlocal x
#         x = 20

#         def innermost():
#             nonlocal x
#             x = 30
#         innermost()

#     inner()

#     print("Outer : ", x)

# outer()


# ------------------------------------------------------------------------------------
# def func1():
#     print("Hello Function 1")


# def func2():
#     func1()
#     print("Hello Function 2")

# func2()


# def third():
#     print("Inside Third")

# def second():
#     print("Inside Second - Start")
#     third()
#     print("Inside Second - End")

# def first():
#     print("Inside First - Start")
#     second()
#     print("Inside First - End")

# first()


# ------------------------------------------

# Recursion : Whenever a function calls itself, it's called recursion

# def printHello(count):
#     if count > 10:
#         return None
#     print(f"Hello --> {count}")
#     printHello(count - 1)

# printHello(1)

"""
def func(parameters) : 
    # base case

    # code

    # func(arguemnt update)

"""

# def f(n):
#     if n > 10:
#         return None

#     print(n)
#     f(n+1)

# f(1)


# def f(n):
#     if n == 0:
#         return
#     print(n)
#     f(n-1)

# f(10)

# def func(n, sum):
#     if n == 0:
#         print(sum)
#         return

#     sum += n 

#     func(n-1, sum)

# func(5, 0)

#  5! = 5 * 4 * 3 * 2 * 1
# def factorial(number, multiplier):
#     if number == 0:
#         print(multiplier)
#         return

#     multiplier *= number

#     factorial(number - 1, multiplier)

# factorial(998, 1)


# 1 2 3 4 5 5 4 3 2 1

# def f(n):
#     if n > 5:
#         return

#     print(n, end=" ")

#     f(n+1)

#     print(n, end=" ")

# f(1)


"""
Input: 5
Output:
5 x 1 = 5
5 x 2 = 10
...
5 x 10 = 50
"""

# def func(n, i=1):
#     if i > 10:
#         return
#     print(f"{n} X {i} = {n*i}")
#     func(n, i+1)

# func(5)

# 0, 1, 1, 2, 3, 5, 8, 13, 21, .....

# Calculate a raised to power b
# 2 ^ 5 = 2 * 2 * 2 * 2 * 2

# def func(num,power,mul=1):
#     if power==0:
#         print(mul)
#         return
#     mul=mul*num    
#     func(num,power-1,mul)    
    
# func(5,3)


# Count digits of a number
# def digitCount(number, count = 0):
#     if number == 0:
#         print(count)
#         return

#     count += 1

#     digitCount(number // 10, count)

# digitCount(12345)


# Sum of digits of a number
# def digitSum(number, sum=0):
#     if number == 0:
#         print(sum)
#         return

#     sum += number % 10

#     digitSum(number // 10, sum)

# digitSum(12345)


# Product of digits

# def digitSum(number, sum=1):
#     if number == 1:
#         print(sum)
#         return

#     sum *= number % 10

#     digitSum(number // 10, sum)

# digitSum(12345)


# ---------------------------------------------------------------



# def add(x):
#     if x == 0:
#         return 0
#     return x + add(x-1)


# def factorial(x):
#     if x == 0:
#         return 1
#     return x * factorial(x-1)

# 5
# print(add(5))
# print(factorial(5))



# String --> Reverse a string 
# Slicing

# def rev(string):
#     if string == "":
#         return ""
#     return  rev(string[1:]) + string[0]


# print(rev("ABCD"))


# def fibonnaci(n):
#     if n <= 1:
#         return n 

#     return fibonnaci(n-1) + fibonnaci(n-2)

# print(fibonnaci(50))


# 
# memo = {}
# memo = dict()

# def fibonnaci(n):
#     if n <= 1:
#         return n 

#     # If our number already exists in memory
#     # then return that number instead of calling other branches
#     if n in memo:
#         return memo[n]
    
#     memo[n] = fibonnaci(n-1) + fibonnaci(n-2)

#     return memo[n]



"""
What is a Lambda Function?
A lambda function is a small, anonymous function that can accept any number of arguments but contains only one expression.

Syntax : 
    lambda arguments: expression

square = lambda x: x ** 2
square(5) 
________________________________________________________________
Component   |	Meaning                                        |
________________________________________________________________
square	    |   Variable storing the function                  |
lambda	    |   Keyword to create an anonymous function        |
x	        |   Parameter                                      |
:	        |   Separates parameters from expression           |
x ** 2	    |   Expression automatically returned              |
________________________________________________________________
"""

# double = lambda n : n * 2
# print(double(2))
# print( (lambda n : n*2)(5) )

# avg = lambda a,b,c : (a+b+c)/3
# print(avg(5, 10, 15))

# print( (lambda a,b,c : (a+b+c)/3)(5,10,15) )

# greet = lambda: "Hello World"
# print(greet())

# Default parameters in lambda functions
# print((lambda x=0, y=0: x+y)(4))


# maximum = lambda a,b: a if a > b else b 
# print(maximum(4,5))

# print((lambda x: "Even" if x % 2 == 0 else "Odd" )(2))

# print( (lambda x: "Positive" if x > 0 else ("Negative" if x < 0 else "Zero"))(-5) )


"""
Where do we actually use Lambda?

Lambda functions are particularly useful when passing a function as an argument to another function.
- map()
- filter()
- reduce()
- sorted()
- min() and max()

________________________________________________________________
Normal function	                Lambda function
________________________________________________________________
Uses def	                    Uses lambda
Has a declared name	            Anonymous by default
Explicit return	                Implicit return of expression
Multiple statements	            Single expression
Suitable for complex logic	    Suitable for short operations, higher order functions such as
                                sort(), filter(), map(), reduce()
________________________________________________________________
"""

# map()
# def square(n):
#     return n ** 2

# sq = lambda x: x**2

numbers = [1, 2, 3, 4, 5]

# print(numbers)
# for i in range(0, len(numbers)):
#     numbers[i] = square(numbers[i])
    # numbers[i] = sq(numbers[i])
# print(numbers)

# print(list(map(square, numbers)))
# print(list(map(sq, numbers)))

# print(list(map(lambda x: x**2, numbers)))
# print(numbers)

# +, -, *, /
# print(list(map(lambda x: x+5, numbers)))
# print(list(map(lambda x: x-5, numbers)))
# print(list(map(lambda x: x/5, numbers)))
# print(list(map(lambda x: x*5, numbers)))


# filter()

# numbers = list(range(1,11))

# evenLsit = list(filter(lambda x: x % 2 == 0, numbers))
# oddLsit = list(filter(lambda x: x % 2 != 0, numbers))

# print(evenLsit)
# print(oddLsit)



from functools import reduce

# reduce(function, iterable)
# numbers = [10, 20, 30, 40, 50]
# reduce_res = reduce(lambda x, y : x + y, numbers)
# print(reduce_res)

# print(reduce(lambda x, y : x * y, numbers))

"""
initial list  : 10, 20, 30, 40, 50

step 1 : take two elements from list
    x = 10 + y = 20 -> 10 + 20 -> 30
    x = 30 , y = 30 -> 60
    x = 60 , y = 40 -> 100
    x = 100, y = 50 -> 150   
"""


# print(reduce(lambda x, y: x if x > y else y, numbers))
""" 
initial list  : 10, 20, 30, 20
    x = 10, y = 20      ->  if x < y    --> x = y
    x = 20, y = 30      ->  if x < y    --> x = y
    x = 30, y = 20      ->  if x < y    --> x = x
    x = 30
"""

# words = ["Hello", "World", ",", "Welcome", "to", "Python"]
# print(reduce(lambda a, b : a + " " + b, words))


# sorted()
# cars = ["Eritgaa", "Suzuki", "Fortuner", "Alto", "K9"]

# print(sorted(cars))
# print(cars)


# result = sorted(cars, key= lambda x : len(x))

"""
current list = ["Eritgaa", "Suzuki", "Fortuner", "Alto", "K9"]
 cars -> lambda x : len(x)
   "Eritgaa" -> 7
   "Suzuki" -> 6, 
   "Fortuner" -> 8, 
   "Alto" -> 4, 
   "K9" -> 2 

   
   K9, Alto, Suzuki, Ertigaa, Fortuner

   """

# print(result)



"""
Task 1: Shopping Bill Calculator
prices = [100, 250, 500, 75, 1000, 50]


Requirements:
1. Filter products costing more than ₹100.
2. Apply 18% GST.
3. Calculate the final bill using reduce().
"""
prices = [100, 250, 500, 75, 1000, 50]

print("Products costing more than 100 : ", list(filter(lambda x: x > 100, prices)))

prices = list(map(lambda x: x + x * 0.18, prices))

print("After 18% GST : ", prices)

print("Final Bill : ", reduce(lambda x, y : x + y, prices))

