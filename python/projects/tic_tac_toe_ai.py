

import math
import random


print("=============================================")
print("        WELCOME TO TIC-TAC-TOE GAME        ")
print("=============================================")

# 🎮 Initialize Game Board
board = [" " for _ in range(9)]


# 🎨 Display Game Board
def print_board():
    print()
    for row in [board[i * 3:(i + 1) * 3] for i in range(3)]:
        print("   | " + " | ".join(row) + " |")
    print()


# 🔢 Display Board Positions
def print_positions():
    print("\n📍 BOARD POSITIONS:")
    for row in [[str(i + 1) for i in range(j * 3, (j + 1) * 3)] for j in range(3)]:
        print("   | " + " | ".join(row) + " |")
    print()


# 🔄 Reset Board
def reset_board():
    global board
    board = [" " for _ in range(9)]


# 🏆 Check Winner
def check_winner(current_board, player):
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for condition in win_conditions:
        if all(current_board[i] == player for i in condition):
            return True

    return False


# 📦 Check Board Full
def is_board_full(current_board):
    return " " not in current_board


# ⚔️ Find Winning or Blocking Move
def find_tactical_move(player):
    for i in range(9):
        if board[i] == " ":
            board[i] = player

            if check_winner(board, player):
                board[i] = " "
                return i

            board[i] = " "

    return None


# 🟢 EASY LEVEL - Random AI
def easy_ai():
    available_moves = [i for i in range(9) if board[i] == " "]
    return random.choice(available_moves)


# 🟡 MEDIUM LEVEL - Strategic AI
def medium_ai():

    # 🎯 AI checks winning move
    move = find_tactical_move("O")
    if move is not None:
        return move

    # 🛡️ AI blocks human winning move
    move = find_tactical_move("X")
    if move is not None:
        return move

    # ⭐ Prefer center
    if board[4] == " ":
        return 4

    # 🔶 Prefer corners
    corners = [0, 2, 6, 8]
    available_corners = [i for i in corners if board[i] == " "]

    if available_corners:
        return random.choice(available_corners)

    # 🎲 Random available move
    return easy_ai()


# 🔴 HARD LEVEL - Minimax Algorithm
def minimax(current_board, depth, is_maximizing):

    if check_winner(current_board, "O"):
        return 10 - depth

    if check_winner(current_board, "X"):
        return depth - 10

    if is_board_full(current_board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if current_board[i] == " ":
                current_board[i] = "O"
                score = minimax(current_board, depth + 1, False)
                current_board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if current_board[i] == " ":
                current_board[i] = "X"
                score = minimax(current_board, depth + 1, True)
                current_board[i] = " "
                best_score = min(score, best_score)

        return best_score


# 🧠 Find Best AI Move
def hard_ai():

    best_score = -math.inf
    best_moves = []

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_moves = [i]

            elif score == best_score:
                best_moves.append(i)

    return random.choice(best_moves)


# 🎚️ Select Difficulty Level
def select_difficulty():

    print("\n" + "=" * 42)
    print("          🎯 SELECT DIFFICULTY")
    print("=" * 42)

    print("  1️⃣  🟢 EASY   - Random AI")
    print("  2️⃣  🟡 MEDIUM - Strategic AI")
    print("  3️⃣  🔴 HARD   - Unbeatable AI")

    print("=" * 42)

    while True:
        choice = input("👉 Select Level (1-3): ")

        if choice == "1":
            return "Easy"

        elif choice == "2":
            return "Medium"

        elif choice == "3":
            return "Hard"

        else:
            print("❌ Invalid choice! Select 1, 2 or 3.")


# 🤖 AI Move According to Difficulty
def get_ai_move(level):

    if level == "Easy":
        return easy_ai()

    elif level == "Medium":
        return medium_ai()

    elif level == "Hard":
        return hard_ai()


# 📊 Main Tournament
def play_game():

    print("\n" + "=" * 45)
    print("       🎮 TIC-TAC-TOE AI TOURNAMENT")
    print("          🤖 HUMAN VS COMPUTER")
    print("=" * 45)

    print("\n👤 YOU = X    🤖 AI = O")

    # 🎚️ Select Difficulty
    level = select_difficulty()

    print(f"\n✅ Selected Level: {level.upper()}")

    # 🔢 Select Rounds
    while True:
        try:
            total_rounds = int(input("\n🔁 Enter Number of Rounds: "))

            if total_rounds > 0:
                break

            print("❌ Enter a number greater than 0.")

        except ValueError:
            print("❌ Please enter a valid number.")

    # 📊 Initialize Score
    human_score = 0
    ai_score = 0
    draws = 0

    # 🎮 Tournament Rounds
    for round_num in range(1, total_rounds + 1):

        reset_board()

        print("\n" + "=" * 45)
        print(f"          🏁 ROUND {round_num}/{total_rounds}")
        print(f"          🎯 LEVEL: {level.upper()}")
        print("=" * 45)

        print_positions()

        while True:

            # 👤 Human Turn
            while True:
                try:
                    move = int(input("👤 Your Move (1-9): ")) - 1

                    if 0 <= move <= 8 and board[move] == " ":
                        board[move] = "X"
                        break

                    print("❌ Invalid position! Choose an empty spot.")

                except ValueError:
                    print("⚠️ Please enter a valid number.")

            print("\n👤 YOUR MOVE:")
            print_board()

            # 🏆 Check Human Win
            if check_winner(board, "X"):
                print("🎉 🏆 YOU WIN THIS ROUND!")
                human_score += 1
                break

            # 🤝 Check Draw
            if is_board_full(board):
                print("🤝 IT'S A DRAW!")
                draws += 1
                break

            # 🤖 AI Turn
            print(f"\n🤖 AI ({level.upper()}) IS THINKING...")

            ai_move = get_ai_move(level)
            board[ai_move] = "O"

            print(f"🤖 AI placed O at position {ai_move + 1}")

            print_board()

            # 🏆 Check AI Win
            if check_winner(board, "O"):
                print("🤖 🏆 AI WINS THIS ROUND!")
                ai_score += 1
                break

            # 🤝 Check Draw
            if is_board_full(board):
                print("🤝 IT'S A DRAW!")
                draws += 1
                break

        # 📊 Live Scorecard
        print("\n" + "=" * 42)
        print("           📊 LIVE SCORECARD")
        print("=" * 42)

        print(f"   🔁 Completed : {round_num}/{total_rounds}")
        print(f"   👤 Human (X) : {human_score} Wins")
        print(f"   🤖 AI (O)    : {ai_score} Wins")
        print(f"   🤝 Draws     : {draws}")

        print("=" * 42)

    # 🏆 FINAL TOURNAMENT RESULT
    print("\n\n" + "=" * 45)
    print("          🏆 FINAL SCORECARD")
    print("=" * 45)

    print(f"   🎯 Difficulty : {level.upper()}")
    print(f"   🔁 Total Rounds: {total_rounds}")
    print(f"   👤 Human Wins : {human_score}")
    print(f"   🤖 AI Wins    : {ai_score}")
    print(f"   🤝 Draws      : {draws}")

    print("=" * 45)

    # 🥇 Declare Overall Winner
    if human_score > ai_score:
        print("   🎉 🏆 OVERALL WINNER: HUMAN (X)!")

    elif ai_score > human_score:
        print("   🤖 🏆 OVERALL WINNER: AI (O)!")

    else:
        print("   🤝 TOURNAMENT RESULT: IT'S A TIE!")

    print("=" * 45)
    print("       ❤️ THANKS FOR PLAYING!")
    print("             👋 GOODBYE!")
    print("=" * 45)


# 🚀 Start Game
if __name__ == "__main__":
    play_game()
