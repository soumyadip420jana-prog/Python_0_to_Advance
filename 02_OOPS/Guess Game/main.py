import random
n=random.randint(1,100)
a=-1
guesses=1;
while(a!=n):
    
    a=int(input("Guess the Number:"))
    if(a>n):
        print("lower Number Please")
        guesses+=1
    elif(a<n):
        print("Higher number Please")
        guesses+=1

print(f"You Have guessed the Number {n} correctly in {guesses} attemps")