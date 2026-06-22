import math

calculations = []

def add(num1, num2):
    solution = num1 + num2
    calculations.append(f'{num1} + {num2} = {solution}')
    print(f'The sum of {num1} and {num2} = {solution}!')

def subtract(num1,num2):
    solution = num1 - num2
    print(f'{num1} minus {num2} = {solution}!')
    calculations.append(f'{num1} - {num2} = {solution}')

def multiply(num1,num2):
    solution = num1 * num2
    print(f'{num1} multiplied by {num2} = {solution}!')
    calculations.append(f'{num1} x {num2} = {solution}')

def divide(num1,num2):
    if num2 == 0:
        return print('Cannot divide by 0!')
    else:
        solution = num1 / num2
        print(f'{num1} divided by {num2} = {solution}!')
        calculations.append(f'{num1} / {num2} = {solution}')

def power(num1,num2):
    solution = num1 ** num2
    print(f'{num1} to the power of {num2} = {solution}!')
    calculations.append(f'{num1} ^ {num2} = {solution}')

def square_root(num1):
    if num1 < 0:
        print('Cannot square root negative numbers!')
    else:
        solution = math.sqrt(num1)
        print(f'The square root of {num1} is {solution}!')
    calculations.append(f'square root of {num1} = {solution}')

def percentage(num1,num2):
    if num2 == 0:
        print('Cannot divide by 0!')
    else:
        solution = round((num1 / num2) * 100)
        print(f'The percentage of {num1} over {num2} = {solution}%')
        calculations.append(f'{num1} / {num2} = {solution}%')

print("\nWelcome to Timo's calculator!")
# while True:
    
#     print("\nWelcome to Timo's calculator!")
#     calculator_choice = input('What would you like to do?\n1. Calculate\n2. View Calculation History\n')
#     if calculator_choice.isalpha():
#             print('invalid value, use only the given numbers')
#     else:        
#         if calculator_choice == '1':
#             calculation_option = input('What calculation method would you like to use?\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Power\n6. Square Root\n7. Percentage\n8. Exit\n')
            
#             if calculation_option == '8':
#                 print('Goodbye!')
#                 break
#             if calculation_option.isalpha():
#                 print('invalid value, use only the given numbers')
#             else:
#                 num1 = float(input('Enter first number: '))

#                 if calculation_option == '6':
#                     square_root(num1)
#                 else:
#                     num2 = float(input('Enter second number:'))
                        
#                     if calculation_option == '1':
#                         add(num1,num2)

#                     elif calculation_option == '2':
#                         subtract(num1,num2)

#                     elif calculation_option == '3':
#                         multiply(num1,num2)

#                     elif calculation_option == '4':
#                         divide(num1,num2)

#                     elif calculation_option == '5':
#                         power(num1,num2)
                        
#                     elif calculation_option == '7':
#                         percentage(num1,num2)
#     if calculator_choice == '2':
#         for calculation in calculations:
#             print(calculation)


