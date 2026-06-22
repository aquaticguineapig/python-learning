import math

def add(num1,num2):
    return num1 + num2
def subtract(num1,num2):
    return num1 - num2
def multiply(num1,num2):
    return num1 * num2
def divide(num1,num2):
    if num2 == 0:
        return('Cannot divide by 0!')
    else:
        return num1 / num2
def power(num1,num2):
    return num1 ** num2
def square_root(num1):
    if num1 < 0:
        return('Cannot square root less than 0!')
    else:
        return math.sqrt(num1)
def percentage(num1,num2):
    if num2 == 0:
        return('Cannot divide by 0!')
    else:
        return num1 / num2 * 100