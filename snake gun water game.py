import time
import random

print("WELCOME TO GAME")
ch=int(input("1-STARTGAME\n2-EXIT\n"))
mode=int(input("1-SINGLE/2-TWO\n"))
if mode==1:
    player1=input("Enter your player1 : ")
    player2=("bot")
elif mode==2:
    player1=input("Enter your player1 : ")
    player2=input("Enter your player2 : ")
point1=0
point2=0
while True:
    while True:
        ch2 = int(input("Choose one for battle\n1-snake\n2-water\n3-gun\n0-point\n"))
        print("GAME start")

        if ch2 == 0:
            print(f"{player1}: {point1}")
            print(f"{player2}: {point2}")
            break

        elif ch2 in [1, 2, 3]:

            if mode == 1:
                ch3 = random.randint(1, 3)
            elif mode == 2:
                ch3 = int(input("Player 2 choose: "))

            n = 3

            while n > 0:
                print(n)
                time.sleep(1)
                n -= 1

            print("BATTLE!")

            if ch2 == ch3:
                print("DRAW!")

            elif (ch2 == 1 and ch3 == 2) or \
                    (ch2 == 2 and ch3 == 3) or \
                    (ch2 == 3 and ch3 == 1):

                print(f"{player1} WON!")
                point1 += 1

            else:
                print(f"{player2} WON!")
                point2 += 1

        else:
            print("Invalid choice\nHehehehe")
