alphabet = 'abcdefghijklmnopqrstuvwxyz'
message = input('what is your message: ')
direction = input('What direction do you want it to shift (f/b): ')
if direction not in['f', 'b']: #if it is not in the list
    print('Only type f or b (forward or backward)')
    exit()
shift = input('How much do you want the message to shift: ')
if not shift.isdigit(): #if it is not a number
    print('You can only shift numbers.')
    exit()
shift = int(shift) #change string into integer
encrypted_message = ''

if direction == 'f':
    direction = 1
elif direction == 'b':
    direction = -1

for char in message.lower():
    if not char.isalpha(): # if it is NOT a letter
        encrypted_message += char #add non alphabetic characters to the end of the message
    else:
        index = alphabet.index(char)     #find the number index of the letter
        new_index = (index + shift * direction) % len(alphabet) #find the new index of the letter with the shift added on
        encrypted_message += alphabet[new_index] #find the letter with the new index and add the new letter to the end of the message
print('encryption = ' + encrypted_message)
