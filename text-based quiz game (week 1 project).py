score = 0
questions = ['Who made this? ', 'What language is this coded in? ', 'How old is the creator of this? ', 'Where does the creator of this come from? ', 'How many brothers does the creator have? ']
answers = [
    ['timo'],
    ['python'],
    ['14', 'fourteen'],
    ['sweden'],
    ['2', 'two'],
]
print('Welcome to the Amazing Quiz Game!')
print('I am going to ask you 5 questions, and you need to answer them all correctly!')
want_to_play = input('Do you want to play? (Y/N): ')
if want_to_play.lower() == 'y':
    for i in range(len(questions)):
        user_answer = input(questions[i])
        if user_answer.lower() in answers[i]:
            print('Correct!')
            score += 1
        else:
            print('Incorrect! The answer was: ' + answers[i][0])
    print('Your final score is...:')
    print(f'{score} out of {len(questions)}')
else:
    print('see you next time!')