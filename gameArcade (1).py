import random


# Number guessing game
def number_guessing_game():
    print("\nNUMBER GUESSING GAME")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Choose a difficulty: ").strip()
    while difficulty not in ["1", "2", "3"]:
        print("Please choose 1, 2, or 3.")
        difficulty = input("Choose a difficulty: ").strip()

    if difficulty == "1":
        low = 1
        high = 50
        print("Easy mode: guess from 1 to 50.")
    elif difficulty == "2":
        low = 1
        high = 100
        print("Medium mode: guess from 1 to 100.")
    elif difficulty == "3":
        low = 1
        high = 200
        print("Hard mode: guess from 1 to 200.")

    attempts = 3

    secret_number = random.randint(low, high)

    for attempt in range(1, attempts + 1):
        while True:
            guess = input("Enter your guess: ").strip()

            if not guess.isdigit():
                print("Please enter a whole number.")
                continue

            guess = int(guess)

            if guess < low or guess > high:
                print("Your guess must be between", low, "and", high)
                continue

            break

        if guess == secret_number:
            print("Correct! You guessed the number.")
            print("You found it in", attempt, "tries.")
            return
        elif guess < secret_number:
            print("Too low.")
        else:
            print("Too high.")

    print("You lost! You're out of attempts.")
    print("The number was", secret_number)


# Rock, paper, scissors game
def get_move(player_name):
    move = input(player_name + ", choose rock, paper, or scissors: ")
    move = move.strip().lower()

    while move not in ["rock", "paper", "scissors"]:
        print("That isn't a valid move. Please try again.")
        move = input(player_name + ", choose rock, paper, or scissors: ")
        move = move.strip().lower()

    return move


def rock_paper_scissors_game():
    print("\nROCK, PAPER, SCISSORS")
    print("Choose a difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    difficulty = input("Difficulty: ").strip()
    while difficulty not in ["1", "2", "3"]:
        print("Please choose 1, 2, or 3.")
        difficulty = input("Difficulty: ").strip()

    if difficulty == "1":
        winning_score = 1
    elif difficulty == "2":
        winning_score = 2
    else:
        winning_score = 3

    player1_score = 0
    player2_score = 0

    while player1_score < winning_score and player2_score < winning_score:
        print("\nScore:", player1_score, "to", player2_score)
        player1_move = get_move("Your move")
        computer_move = random.choice(["rock", "paper", "scissors"])
        print("Computer chose:", computer_move)
        player2_move = computer_move

        if player1_move == player2_move:
            print("It's a draw!")

        elif player1_move == "rock" and player2_move == "scissors":
            print("Player 1 wins this round!")
            player1_score += 1

        elif player1_move == "paper" and player2_move == "rock":
            print("Player 1 wins this round!")
            player1_score += 1

        elif player1_move == "scissors" and player2_move == "paper":
            print("Player 1 wins this round!")
            player1_score += 1

        else:
            print("Computer wins this round!")
            player2_score += 1

    print("\nFinal score:", player1_score, "to", player2_score)

    if player1_score > player2_score:
        print("You win the match!")
    else:
        print("Computer wins the match!")


# Word scramble game
def word_scramble_game():
    print("\nWORD SCRAMBLE")

    words = ["planet", "guitar", "puzzle", "forest", "bridge"]
    clues = [
        "A large object that orbits a star.",
        "A musical instrument with strings.",
        "A game or problem that tests your thinking.",
        "A large area covered with trees.",
        "A structure built to cross over something.",
    ]

    word_number = random.randint(0, len(words) - 1)
    word = words[word_number]
    clue = clues[word_number]

    letters = list(word)
    random.shuffle(letters)
    scrambled_word = "".join(letters)

    # Make sure the letters are actually scrambled.
    if scrambled_word == word:
        first_letter = scrambled_word[0]
        second_letter = scrambled_word[1]
        scrambled_word = second_letter + first_letter + scrambled_word[2:]

    print("Unscramble this word:", scrambled_word)
    print("Clue:", clue)

    for attempt in range(1, 4):
        guess = input("Your answer: ").strip().lower()

        if guess == word:
            print("Correct! The word was", word)
            return
        elif attempt < 3:
            print("Try again.")

    print("Out of guesses!")
    print("The word was", word)


# Main arcade menu
while True:
    print("\n========================")
    print("    PYTHON GAME ARCADE")
    print("========================")
    print("1. Number Guessing Game")
    print("2. Rock, Paper, Scissors")
    print("3. Word Scramble")
    print("4. Quit")

    choice = input("Choose a game: ").strip()

    if choice == "1":
        number_guessing_game()
    elif choice == "2":
        rock_paper_scissors_game()
    elif choice == "3":
        word_scramble_game()
    elif choice == "4":
        print("Thanks for playing!")
        break
    else:
        print("Invalid choice.")
