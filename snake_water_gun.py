'''
1 for snake
-1 for water
0 for gun
'''

import random

computer = random.choice([-1, 0, 1])
you = input("Enter your choice (s for Snake, w for Water, g for Gun): ")
you_dict = {"s": 1, "w": -1, "g": 0}

if you not in you_dict:
    print("Invalid choice")
else:
    you = you_dict[you]

    if (computer == -1 and you == 1) or (computer == 0 and you == -1) or (computer == 1 and you == 0):
        print("You win")
    elif computer == you:
        print("It's a tie")
    else:
        print("You lose")