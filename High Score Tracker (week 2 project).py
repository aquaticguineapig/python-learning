try:
  with open("high_score.txt", 'r') as file:
        high_score = file.read()
        high_score = int(high_score)
except:
    high_score = 0
score = 0
quiz = {
    'Who made this? ' : ['timo'],
    'What language is this written in? ' : ['python'],
    'How old is the creator of this quiz? ' : ['14', 'fourteen'],
    'What does the creator want to be when he is an adult? ' : ['software engineer', 'a software engineer'],
    'Is the creator cool? ' : ['yes']
}
print('Welcome to the Amazing Quiz Game!')
print('I am going to ask you 5 questions, and you need to answer them all correctly!')
want_to_play = input('Do you want to play? (Y/N): ')
if want_to_play.lower() == 'y':
    for question, answers in quiz.items():
        user_answer = input(question)
        if user_answer.lower() in answers:
            print('correct!')
            score += 1
        else:
            print(f'Wrong, the answer was {answers}')

    if score > high_score:
        with open("high_score.txt", 'w') as file:
            file.write(str(score))
        print(f'Congratulations! New High Score! {score} out of 5!')
    else:
        print(f'score = {score} out of 5!')
else:
    print('See ya!')