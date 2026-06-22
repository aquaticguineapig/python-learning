#this is to help me understand persistent data
with open("score.txt", 'r') as file:
    score = file.read()
    score = int(score)
while True:
    print(f'\nScore = {score}')
    add_or_subtract = input('\nWould you like to add or subtract 1 to your score? (Y/N)\n')
    if add_or_subtract.lower() == 'y':
        score += 1
        print('Added 1 to Score!')
    elif add_or_subtract.lower() == 'n':
        score -= 1
        print('Subtracted 1 to score!')
    else:
        print('Invalid input')
    with open("score.txt", 'w') as file:
        file.write(str(score))
