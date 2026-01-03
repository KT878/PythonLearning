#-------------------------------------------------------------------------------
# Change History
#-------------------------------------------------------------------------------
# Date:       2026-01-03
# Author:     Kshitij Tonpe
# Description:
#   This is a python program for a OG game of Stone,Paper & Scissor.
#-------------------------------------------------------------------------------

#sys module to exit a program gracefully.
import sys 
#random is to generate random numbers
import random


while 1==1: 
    computer=-1

    computer=random.randint(1,3)
    yourstr= input ("ENTER YOUR CHOICE (Stone=st, Paper=pa, Scissor=sc and for exit enter ex): ")
    if yourstr=="ex":
        sys.exit()

    youDICT ={"st":1,"pa":2,"sc":3}
    reverseDICT = {1:"Stone",2:"Paper",3:"Scissor"}
    if yourstr in youDICT :
        you=youDICT[yourstr]
        print(f"You chose {reverseDICT[you]}\ncomputer chose {reverseDICT[computer]}")
        if(computer==you):
            print("GAME DRAW")
        elif (computer==1 and you==2):# stone vs paper
            print("HEY YOU WIN !!")
        elif (computer==1 and you==3):# stone vs scissor
            print("YOU HAVE LOST :(")
        elif(computer==2 and you==1):# paper vs stone
            print ("YOU HAVE LOST :(")
        elif (computer==2 and you==3):# paper vs scissor
            print(" HEY YOU WIN!!")
        elif(computer==3 and you==2): # scissor vs paper
            print("YOU HAVE LOST :(")
        elif(computer==3 and you==1): #scissor vs stone
            print ("HEY YOU WIN!!")
    else:
        print("You have entered the wrong choice: "+yourstr)



