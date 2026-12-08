import random
'''
1 for the snake
-1 for the water
0 for the gun
'''

computer=random.choice([-1,0,1]);
youstr=input("Enter Your Choice:")

youDict={
    "s":1,"w":-1,"g":0
}
reverseDict={1:"Snake",-1:"Water",0:"Gun"}

you=youDict[youstr]

print("You choose:", reverseDict[you])


print("Computer Choose:", reverseDict[computer])


if(computer == you):
    print("Draw!")

else:
    if(computer == -1 and you == 1):
        print("You win!")

    elif(computer == -1 and you == 0):
        print("You Lose!")

    elif(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 1 and you == 0):
        print("You Win!")

    elif(computer == 0 and you == -1):
        print("You Win!")

    elif(computer == 0 and you == 1):
        print("You Lose!")

    else:
        print("Something went wrong!")