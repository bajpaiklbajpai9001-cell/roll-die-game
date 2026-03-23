import random

emojies={'r':'🪨','p':'📄','s':'✂️'}
choices=('r','p','s')

while True:    
 user_choise=input("enter your choise between r,p s") .lower()
 if user_choise not in choices:
    print('invalid coos')
    continue
 computer_choise=random.choice(choices)

 print(f"you choise {emojies[user_choise]}")
 print(f"compuuter choise {emojies[computer_choise]}")
 if user_choise==computer_choise:
    print('tie')
 elif user_choise=='r' and computer_choise=='s' or user_choise=='p' and computer_choise=='r' or user_choise=='s' and computer_choise=='p':
    print('"you win')
else:
    print('you lose')
    