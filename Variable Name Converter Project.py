conversions = []
def convert_to_snake_case(variable_name):
    snake_cased_variable_name = ['_' + char.lower() if char.isupper() else char for char in variable_name]
    return ''.join(snake_cased_variable_name).strip('_')
def convert_to_kebab_case(variable_name):
    kebab_cased_variable_name = ['-' + char.lower() if char.isupper() else char for char in variable_name]
    return ''.join(kebab_cased_variable_name).strip('-')
def convert_to_camel_case(variable_name):
    pass
def convert_to_upper_case(variable_name):
    upper_case_variable_name = [char.upper() for char in variable_name]
    return ''.join(upper_case_variable_name)
def convert_to_pascal_case(variable_name):
    pass
def conversion_history():
    for conversion in conversions:
        print(f'{conversion}  ')

def main():
    while True:
        print('\nWelcome to the Variable Name Converter!')
        print('\nPlease choose an option:')
        user_choice = input('\n1. Convert Variable Name \n2. View Conversion History \n3. Exit\n')
        if user_choice == '1':
            variable_name = input('Enter your variable name: ')
            chosen_case = input('What case would you like to convert to? \n1. Snake case\n2. Kebab case\n3. Camel case\n4. Upper case\n5. Pascal case\n')
            if chosen_case == '1':
                case_converted_into = 'Snake case'
                converted_variable = convert_to_snake_case(variable_name)
                print(f'Snake case: {convert_to_snake_case(variable_name)}')
            elif chosen_case == '2':
                case_converted_into = 'Kebab case'
                converted_variable = convert_to_kebab_case(variable_name)
                print(f'Kebab case: {convert_to_kebab_case(variable_name)}')
            elif chosen_case == '3':
                case_converted_into = 'Camel case'
                converted_variable = convert_to_camel_case(variable_name)
                print(f'Camel case: {convert_to_camel_case(variable_name)}')
            elif chosen_case == '4':
                case_converted_into = 'Uppercase'
                converted_variable = convert_to_upper_case(variable_name)
                print(f'Upper case: {convert_to_upper_case(variable_name)}')
            elif chosen_case == '5':
                case_converted_into = 'Pascal case'
                converted_variable = convert_to_pascal_case(variable_name)
                print(f'Pascal case: {convert_to_pascal_case(variable_name)}')
            conversions.append({'Variable Name' : variable_name, 'Converted into' : case_converted_into, 'Converted Variable' : converted_variable})
        if user_choice == '2':
            conversion_history()
        if user_choice == '3':
            print('Come back soon!')
            exit()

main()