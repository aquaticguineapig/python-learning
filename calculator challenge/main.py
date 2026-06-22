import operations
try: 
    with open('calculations.txt', 'r') as file:
        calculations = file.read()
except FileNotFoundError:
    calculations = ""
    
choices = {
    "1": {
        "name" : "Addition",
        "function" : operations.add
    },
    "2": {
        "name": "Subtract",
        "function": operations.subtract
    },
    "3": {
        "name": "Multiply",
        "function": operations.multiply
    },
    "4": {
        "name": "Division",
        "function": operations.divide
    },
    "5": {
        "name": "Power",
        "function": operations.power
    },
    "6": {
        "name": "Square Root",
        "function": operations.square_root
    },
    "7": {
        "name": "Percentage",
        "function": operations.percentage
    },
    "h": {
        "name": "View History"
    }
}
symbols = {
    "1": '+',
    "2": '-',
    "3": '*',
    "4": '/',
    "5": '^',
    "6": 'square root',
    "7": '%'
    
}

print("Welcome to Timo's calculator!")
def main():
    while True:
        for choice, operation in choices.items():
            print(choice, operation["name"])
            
        choice = input('Enter choice: ')
        if choice not in choices:
            print('Only use one of the characters given')
            continue
        if choice.lower() == 'h':
            try:
                with open("calculations.txt", 'r') as file:
                    print(file.read())
            except FileNotFoundError:
                print('No history found')
            continue
        if choice == '6':
            try:
                num1 = float(input('Enter your number: '))
            except ValueError:
                print('Only enter numbers.')
                continue
            result = choices[choice]["function"](num1)
            print(result)
            
            with open('calculations.txt', 'a') as file:
                file.write(f'{symbols[choice]} of {num1} = {result}\n')
        else:
            try:
                num1 = float(input('Enter your first number: '))
                num2 = float(input('Enter your second number: '))
            except ValueError:
                print('Only enter numbers.')
                continue
            result = choices[choice]["function"](num1,num2)

            if choice == '7':
                print(f'{result}%')
                with open('calculations.txt', 'a') as file:
                    file.write(
                        f'{num1}{symbols[choice]}{num2} = {result}%\n'
                    )
            else:
                print(result)
                with open('calculations.txt', 'a') as file:
                    file.write(
                        f'{num1}{symbols[choice]}{num2} = {result}\n'
                    )
            answer = input('Would you like to do another calculation? (y/n) ').lower()
            if answer.lower() == 'n':
                print('Bye!')
                break
main()
