import random
 
while True:
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
 
    print("Die 1:", die1)
    print("Die 2:", die2)
    print("Total:", die1 + die2)
 
    again = input("Roll again? (yes/no): ")
    if again.lower() != "yes":
        break
 
print("Thanks for playing!")
