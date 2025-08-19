import random


emojis={'r':'🪨', 's':'✂️', 'p':'📜'} #dictionnaire
choices=('r','p','s')#on a mis une tupple au lieu d'une liste car cette derniere peut etre accidentelement modifiée au long du programme avec un remove ou add ,mais un tupple est fais seulement pour lire 
while True:
    choice=input("enter your choice r/p/s  : ").lower()

    if choice not in choices:
        print("invalid choice !")
        continue #permet de faire un saut au debut de la boucle while histoire de reposer la meme qst au user 

    cp_choice=random.choice(choices)


    print(f"you chose {emojis[choice]}")
    print(f"computer chose {emojis[cp_choice]}")


    #determine the winner 
    #le \ c pour dire que la ligne de code s'ettire sur plusieurs lignes

    if choice == cp_choice:
        print("Tie !")
    elif \
    (choice =='s' and cp_choice=='p') or\
    (choice=='r' and cp_choice=='s')or\
    (choice=="r" and cp_choice=="p"):

        print('You Win !')
    else:
        print("you lose !")
    should_continue=input('continue ? (y/n) : ').lower()
    if should_continue == 'n':
        break
    
        