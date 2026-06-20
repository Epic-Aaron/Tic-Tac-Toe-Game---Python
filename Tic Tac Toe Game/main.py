import random

def numbered_board_layout():

    display = [
        board[i] if board[i] != " " else str(i + 1)
        for i in range(9)
    ]

    print(display[0], "|", display[1], "|", display[2])
    print("---------")
    print(display[3], "|", display[4], "|", display[5])
    print("---------")
    print(display[6], "|", display[7], "|", display[8])

def user_play():
    while True:
        try:
            player_tile = int(input("Your Turn (1-9): ")) - 1
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        if player_tile not in range(0, 9):
            print("invalid selection.")
            numbered_board_layout()
            continue

        if board[player_tile] == " ":
            board[player_tile] = player_letter
            return
        else:
            print(f'Position {player_tile + 1} is already occupied.')
            numbered_board_layout()

def computer_play():

    # Can computer win?
    move = find_winning_move(computer_letter)

    if move is not None:
        board[move] = computer_letter
        print("Computer played.")
        numbered_board_layout()
        return

    # Must block player?
    move = find_winning_move(player_letter)

    if move is not None:
        board[move] = computer_letter
        print("Computer played.")
        numbered_board_layout()
        return

    # Otherwise random
    while True:
        computer_tile = random.randint(0, 8)

        if board[computer_tile] == " ":
            board[computer_tile] = computer_letter
            print(f"computer played on position {computer_tile + 1}")
            numbered_board_layout()
            return

def check_winner():
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]
    for combo in winning_combinations:

        if (
                board[combo[0]] == board[combo[1]] == board[combo[2]]
                and
                board[combo[0]] != " "
        ):
            return board[combo[0]]

    return None

def check_draw():
    return ' ' not in board

def find_winning_move(letter):
    for i in range(9):

        if board[i] == " ":

            board[i] = letter

            if check_winner() == letter:
                board[i] = " "
                return i

            board[i] = " "

    return None

while True:
    # Reset board for new game
    board = [" "] * 9
    print("Welcome to Tic Tac Toe!")

    player_letter = input("Choose 'x' or 'o': ").lower()
    while player_letter not in ("x", "o"):
        player_letter = input("Choose 'x' or 'o': ").lower()

    first_player = input("Do you want to play first? (y/n): ").lower()
    while first_player not in ("y", "n"):
        first_player = input("Do you want to play first? (y/n): ").lower()

    if player_letter == "x":
        computer_letter = "o"
    else:
        computer_letter = "x"

    numbered_board_layout()

    if first_player == "n":
        computer_play()

    while True:
        user_play()

        winner = check_winner()
        if winner:
            if winner == player_letter:
                print("You win!")
            else:
                print("Computer wins!")
            break

        elif check_draw():
            print("It's a draw!")
            break

        computer_play()

        winner = check_winner()
        if winner :
            if winner == player_letter:
                print("You win!")
            else:
                print("Computer wins!")
            break

        elif check_draw():
            print("It's a draw!")
            break

    play_again = input("Play again? (y/n): ").lower()

    if play_again != "y":
        print("Bye!")
        break






