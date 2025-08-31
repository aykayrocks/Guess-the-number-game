#Number guessing game in Python
import random
def game():
    no= random.randint(1,100)
    att=0
    print("\n****Can you guess the number I'm thinking? It's between 1 and 100!****")
    while True:
        i= input("Enter your guess: ")
    
        if i.isdigit()== False:
           print("That's not a number!Please enter a number")
           continue
        
        else:
            i=int(i)
            if i<no:
                print("Nah, too less")
                att+=1
            if i>no:
                print("Nah, too big")
                att+=1
            if i==no:
                   print("\nYay! You guessed it right! Congratulations")
                   print("Here's how many attempts it took you: ",att)
                   break
        
    return att
    
    
def main():
    highsco=0
    while True:
        print("\n-----MENU-----\t")
        print("1.PLAY")
        print("2.HIGH SCORES")
        print("3.EXIT\n")
        i= input("Enter your choice-->")

        if i=="1":
            att= game()
            if highsco==0 or att<highsco:
                highsco= att
                print("You hit a new high score!")
        elif i=="2":
            print("Current high score: ",highsco)
        elif i=="3":
            print("Thanks for playing! See you next time <3")
            break
        else:
            print("Wrong input! You are supposed to enter 1,2 or 3")
        
main()
        
            
    


    
           


           
