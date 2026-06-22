score = 0
quiz = {
    'Who made this? ' : ['timo'],
    'What language is this written in? ' : ['python']
}
print('Welcome to the Amazing Quiz Game!')
print('I am going to ask you 5 questions, and you need to answer them all correctly!')
want_to_play = input('Do you want to play? (Y/N): ')
if want_to_play.lower() == 'y':
    for question, answers in quiz.items():
        user_answer = input(question)
        if user_answer in answers:
            print('correct!')
        else:
            print(f'Wrong, the answer was {answers}')
else:
    print('See ya!')