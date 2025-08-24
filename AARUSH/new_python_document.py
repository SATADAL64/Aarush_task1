# it is a simple stone,paper scissor game in which we have to submit our reply out of any three rock,paper,scissors in which the computer will give a radnom output
# in accordance to that you will be given a rank and also perks with which you can buy items at game store
# tech stack:-python

import random

def get_computer_choice():
    return random.choice(["rock", "paper", "scissors"])

def get_winner(player, computer):
    if player == computer:
        return "draw"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

def get_rank(wins):
    if wins <= 2:
        return "Beginner"
    elif wins <= 5:
        return "Intermediate"
    elif wins <= 9:
        return "Advanced"
    else:
        return "Pro"

def show_store(coins):
    store = {
        "1": ("Sword", 20),
        "2": ("Shield", 30),
        "3": ("Potion", 15),
        "4": ("Crown", 50),
    }
    print("\n===== GAME STORE =====")
    print(f"You have {coins} coins\n")
    for key, (item, cost) in store.items():
        print(f"{key}. {item} - {cost} coins")
    print("5. Exit store")

    inventory = []
    while True:
        choice = input("\nEnter item number to buy (or 5 to exit): ").strip()
        if choice == "5":
            break
        if choice in store:
            item, cost = store[choice]
            if coins >= cost:
                coins -= cost
                inventory.append(item)
                print(f"Bought {item}! Remaining coins: {coins}")
            else:
                print("Not enough coins!")
        else:
            print("Invalid choice.")
    return inventory, coins

def play_game():
    print("\n" + "="*27)
    print("        GAME!!!        ")
    print("="*27 + "\n")

    player_score = 0
    computer_score = 0
    game_history = []
    coins = 0  # perks/coins

    while True:
        player_choice = input("Your move [rock/paper/scissors/history/quit]: ").lower().strip()

        if player_choice == "quit":
            print("\n===== Final Results =====")
            print("Final Score -> Player:", player_score, "Computer:", computer_score)
            print("Your Rank:", get_rank(player_score))
            print("You earned", coins, "coins")

            # Go to game store
            inventory, coins = show_store(coins)
            if inventory:
                print("\nYour Inventory:", ", ".join(inventory))
            else:
                print("\nYou didn't buy anything this time.")
            break

        if player_choice == "history":
            if not game_history:
                print("No games played yet.")
            else:
                print("\n===== Game History =====")
                for i, record in enumerate(game_history, 1):
                    print(f"Round {i}: You chose {record['player']}, "
                          f"Computer chose {record['computer']} -> {record['result']}")
            continue

        if player_choice not in ["rock", "paper", "scissors"]:
            print("Invalid choice. Try again!")
            continue

        computer_choice = get_computer_choice()
        winner = get_winner(player_choice, computer_choice)

        if winner == "draw":
            result = "Draw"
            print("It's a draw!")
        elif winner == "player":
            result = "You win"
            print("You win this round! +10 coins")
            player_score += 1
            coins += 10
        else:
            result = "Computer wins"
            print("Computer wins this round!")
            computer_score += 1

        game_history.append({
            "player": player_choice,
            "computer": computer_choice,
            "result": result
        })

        print("Computer chose:", computer_choice)
        print("Score -> Player:", player_score, "Computer:", computer_score)
        print("Current Rank:", get_rank(player_score))
        print("Coins:", coins)

# Start the game
play_game()
