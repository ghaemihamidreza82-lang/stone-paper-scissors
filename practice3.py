import sys
import random
your_input = input(
    '\n\nEnter a number: \n1 :stone\n2 :paper\n3 :scissors\n\n ')
if not your_input.isdigit():
    print('Enter a valid number\n\n')
    sys.exit
else:
    your_chice = int(your_input)
    if (3 < your_chice or your_chice < 0):
        print('Enter 1 or 2 or 3\n\n')
        sys.exit()

    computer_value = random.choice('123')
    computer_choice = int(computer_value)
    print('your choice is :' + your_input + '\ncomputer choice is :' + computer_value
          )
    if your_chice == 1 and computer_choice == 3:
        print('you win!\n\n')
    elif your_chice == 2 and computer_choice == 1:
        print('you win!\n\n')
    elif your_chice == 3 and computer_choice == 2:
        print('you win!\n\n')
    elif your_chice == computer_choice:
        print(' tie game!\n\n')
    else:
        print('computer win!\n\n')
