import random

ROCK='r'
SCISSORS='s'
PAPER='p'
#on a declaré ces choix dans des constantes ,car en cas de faute de frappe(typo) un probleme surviendra , donc ceci est une meilleure pratique
emojis={ROCK:'🪨', SCISSORS:'✂️', PAPER:'📜'} #dictionnaire
choices=tuple(emojis.keys())#on a mis une tupple au lieu d'une liste car cette derniere peut etre accidentelement modifiée au long du programme avec un remove ou add ,mais un tupple est fais seulement pour lire 
#emojis.keys renvoit un dict_keys,donc on le met dans la fonct tuple pour le transformer en tuple , cette methode consiste a ne pas repeter les clés (r,s,p) dans choices deja declarées dans emojis , ca s'appele DRY(dont repeat your self)

def get_user_choice():
    while True:
        choice=input("enter your choice r/p/s  : ").lower()

        if choice in choices:
            return choice
        else:
            print("invalid choice !")
        # continue #permet de faire un saut au debut de la boucle while histoire de reposer la meme qst au user 

def display_choice(choice,cp_choice):
    print(f"you chose {emojis[choice]}")
    print(f"computer chose {emojis[cp_choice]}")



#determine the winner 
#le \ c pour dire que la ligne de code s'ettire sur plusieurs lignes
def determine_winner(choice,cp_choice):
    if choice == cp_choice:
        print("Tie !")
    elif \
    (choice ==SCISSORS and cp_choice==PAPER) or\
    (choice==ROCK and cp_choice==SCISSORS)or\
    (choice==ROCK and cp_choice==PAPER):

        print('You Win !')
    else:
        print("you lose !")

def play_game():
    #MAIN
    while True:   
        choice=get_user_choice()

        cp_choice=random.choice(choices)

        display_choice(choice,cp_choice)

        determine_winner(choice,cp_choice)

        should_continue=input('continue ? (y/n) : ').lower()
        if should_continue == 'n':
            break
play_game()






    


   

    
    
    
        