with open("high_score.txt", 'r') as file:
    high_score = file.read()
score = input('What is your score? ')
if int(score) > int(high_score):
    with open("high_score.txt", 'w') as file:
        file.write(score)
    with open("high_score.txt", 'r') as file:
        high_score = file.read()
    print('Wow, a new high score! ' + high_score)
elif int(score) < int(high_score):
    print('Close! High score = ' + high_score)
elif int(score) == int(high_score):
    print('Tied high score of ' + high_score + '!')