import random
options= ("snake","water","gun")    

print("________Welcome to !!'Snake_Water_Gun'!! Game_______\n  ")

print("="*50)

#score system
rounds=0
score_user=0
score_computer=0
Tie=0

#function for game
def game(): 
    global score_user,score_computer,rounds,Tie
    computer=random.choice(options) 
  
    user=input("CHOOSE FROM 'Snake','Water','Gun': ").strip().lower()
    if user not in options:
        print("invalid option") 
        exit()

    
    
    
# results

    print("_"*40)
    print(f"you chose: {user}")
    print(f"computer chose: {computer}")
    print("-"*40)
        
    check(user,computer)
    print(f"\nROUNDS PLAYED:{rounds}")
     
    #rounds
    if rounds==5:
        print("="*40)
        print("\nGAME OVER!!!!")
        print(f"""
              Rounds played:{rounds}\n 
              Your score:{score_user}\n 
              computer score:{score_computer}\n 
              TIE:{Tie}""")
        
        
        print("-" * 40)
        if score_user > score_computer:
            print("🏆 FINAL RESULT: YOU WIN THE GAME!!! 🏆")
        elif score_user == score_computer:
            print("🤝 FINAL RESULT: ITS A TIE GAME! 🤝")
        else:
            print("😭 FINAL RESULT: ohh! YOU LOSE!! 😭")
        print("-" * 40)
        
        ##asking user  for playing again and resettinng scores
        play_again=(input("if you want to paly game again(yes /no):")).strip().lower()
        if play_again=="yes" :
            score_user=0
            score_computer=0
            rounds=0
            Tie=0
            print("\n" + "="*40 + "\nSTARTING A NEW GAME...\n" + "="*40)
            game()


        ##end    
        elif play_again=="no":
            print("\nthanks for playing")
            exit()
        else:
            print ("Invalid Choice!!")
            exit()
            
    else :
        game()

    

# function that checks who win
def check(user, computer):
        global score_computer,score_user,rounds,Tie
        if user == computer:
            print("IT'S A TIE!!!\n")
            rounds+=1
            Tie+=1


        elif ((user=="water"and computer=="gun") or
            (user=="gun"and computer=="snake") or
            (user=="snake"and computer=="water")):
            print("YOU WIN!!!\n")
            score_user+=1
            rounds+=1


        else: 
         print("YOU LOST!!!\n")
         score_computer+=1
         rounds+=1
game()
#code by KAILASH PANDEY