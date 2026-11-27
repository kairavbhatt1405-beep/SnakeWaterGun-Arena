import random

print("WELCOME TO GAME")
ch=int(input("1-STARTGAME\n2-EXIT\n"))
player1=0
player2=0
while True:
    if ch==1:
        ch1=int(input("1-snake\n2-water\n3-gun\n0-point\n"))
        player1=ch1
        player2=random.randint(1,3)
        if player1==1 and player2==1:
            print("tie")
        elif player1==2 and player2==2:
            print("tie")
        elif player1==3 and player2==3:
            print("tie")
        elif player1==1 and player2==2:
             print("won")
             player1=+1
        elif player1==1 and player2==3:
            print("loss")
            player2=+1
        elif player1==2 and player2==1:
            print("lose")
            player2=+1
        elif player1==2 and player2==3:
            print("won")
            player1=+1
        elif player1==3 and player2==1:
            print("won")
            player1=+1
        elif player1==3 and player2==2:
            print("lose")
            player2=+1
        elif player1==0:
            print(f"kairav",{player1},"ishu",{player2})
    elif ch==2:
        print(f"kairav {player1}")
        break
                      
    else:
        print("invalid choice")