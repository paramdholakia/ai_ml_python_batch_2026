# ==================================================
#                   TIC TAC TOE
# ==================================================
# Description:
# A two-player Tic Tac Toe game using functions.
# The first player to win 3 rounds wins the game.
# ==================================================


def display_board(board):
    """
    Displays the current Tic Tac Toe board.

    Parameter:
        board (list): List containing 9 board positions.

    Return:
        None
    """

    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def check_winner(board, player_move):
    """
    Checks whether the current player has won the round.

    Parameters:
        board (list): Current Tic Tac Toe board.
        player_move (str): Current player's symbol (X or O).

    Return:
        bool: True if the player wins, otherwise False.
    """

    win_conditions = [
        # Horizontal combinations
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],

        # Vertical combinations
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],

        # Diagonal combinations
        [0, 4, 8],
        [2, 4, 6]
    ]

    # Check every possible winning combination
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] == player_move:
            return True

    return False


def play_game():
    """
    Controls the entire Tic Tac Toe game, including:

    - Player registration
    - Player turns
    - Position validation
    - Winner detection
    - Score management
    - Board resetting
    - Final winner declaration

    Return:
        None
    """

    # Initialize the game board
    board = [
        "1", "2", "3",
        "4", "5", "6",
        "7", "8", "9"
    ]

    # Set O initially so that X gets the first turn
    player_symbol = "O"

    # ----------------------------------------------
    # Player Registration
    # ----------------------------------------------

    print("=" * 50)
    print(" WELCOME TO TIC TAC TOE ".center(50, "="))
    print("=" * 50)

    player1_name = input("Enter Player 1 (X) Name : ")
    player1_score = 0

    player2_name = input("Enter Player 2 (O) Name : ")
    player2_score = 0

    print("=" * 50)

    # ----------------------------------------------
    # Main Game Loop
    # ----------------------------------------------

    # Continue until either player wins 3 rounds
    while player1_score != 3 and player2_score != 3:

        display_board(board)

        # Switch the current player's symbol
        if player_symbol == "X":
            player_symbol = "O"
        elif player_symbol == "O":
            player_symbol = "X"

        # Display the current player's name
        if player_symbol == "X":
            print(f"Player {player1_name} (X) is playing.")
        else:
            print(f"Player {player2_name} (O) is playing.")

        # Accept the player's desired board position
        position = int(input("Enter your position (1-9) : "))

        # Validate the position and check availability
        while (
            position < 1
            or position > 9
            or board[position - 1] == "X"
            or board[position - 1] == "O"
        ):
            print("\nInvalid position!")
            print("Choose an available position between 1 and 9.")

            display_board(board)

            position = int(input("Enter your position (1-9) : "))

        # Convert the position into a list index
        position -= 1

        # Place the player's symbol on the board
        board[position] = player_symbol

        # ------------------------------------------
        # Round Winner Detection
        # ------------------------------------------

        if check_winner(board, player_symbol):

            print("=" * 50)
            print(" ROUND COMPLETED ".center(50, "="))
            print("=" * 50)

            display_board(board)

            # Update the winning player's score
            if player_symbol == "X":
                player1_score += 1
                print(f"{player1_name} (X) wins this round!")
            else:
                player2_score += 1
                print(f"{player2_name} (O) wins this round!")

            # Display the current scorecard
            print()
            print(" SCORECARD ".center(50, "="))
            print(f"{player1_name + ' (X)':<40}{player1_score:>10}")
            print(f"{player2_name + ' (O)':<40}{player2_score:>10}")
            print("=" * 50)

            input("\nPress Enter to continue...")

            # Reset the board for the next round
            board = [
                "1", "2", "3",
                "4", "5", "6",
                "7", "8", "9"
            ]

            print("\n")

        else:
            continue

    # ----------------------------------------------
    # Final Winner Declaration
    # ----------------------------------------------

    print()
    print("=" * 50)
    print(" GAME COMPLETED ".center(50, "="))
    print("=" * 50)

    if player1_score == 3:
        print(f"Congratulations, {player1_name}! You won!")
    else:
        print(f"Congratulations, {player2_name}! You won!")

    # Display the final scorecard
    print()
    print(" FINAL SCORECARD ".center(50, "="))
    print(f"{player1_name + ' (X)':<40}{player1_score:>10}")
    print(f"{player2_name + ' (O)':<40}{player2_score:>10}")
    print("=" * 50)


# ==================================================
#                  PROGRAM EXECUTION
# ==================================================

play_game()