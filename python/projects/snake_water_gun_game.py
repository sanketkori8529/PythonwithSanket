import random

'''
1 for snake
-1 for water
0 for gun
'''

youDict = {"s": 1, "w": -1, "g": 0}
choiceDict = {1: "Snake", -1: "Water", 0: "Gun"}

rounds = int(input("How many rounds do you want to play? "))

user_score = 0
comp_score = 0

for r in range(1, rounds + 1):
    print(f"\n--- Round {r} ---")
    
    # Generate a new random choice for the computer in every round
    computer = random.choice([1, -1, 0])
    youstr = input("Enter your choice (s/w/g): ").lower()

    if youstr not in youDict:
        print("Invalid choice! Round skipped.")
        continue

    you = youDict[youstr]
    print("Computer chose:", choiceDict[computer])

    if computer == you:
        print("It's a draw")

    elif (computer == -1 and you == 1) or (computer == 1 and you == 0) or (computer == 0 and you == -1):
        print("You win this round!")
        user_score += 1

    else:
        print("You lose this round!")
        comp_score += 1

# Final Scoreboard
print("\n====================")
print("     GAME OVER      ")
print("====================")
print(f"Your Score: {user_score}")
print(f"Computer Score: {comp_score}")

if user_score > comp_score:
    print("Congratulations! You won the match!")
elif comp_score > user_score:
    print("Computer won the match! Better luck next time.")
else:
    print("The match ended in a tie!")
