import math

def print_board(board):
    print("\n")
    print(f" {board[0]} │ {board[1]} │ {board[2]}")
    print("───┼───┼───")
    print(f" {board[3]} │ {board[4]} │ {board[5]}")
    print("───┼───┼───")
    print(f" {board[6]} │ {board[7]} │ {board[8]}")
    print("\n")


def check_winner(board, player):
    win_patterns = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]

    for pattern in win_patterns:
        if board[pattern[0]] == board[pattern[1]] == board[pattern[2]] == player:
            return True

    return False


def is_draw(board):
    return " " not in board


def player_move(board):
    while True:
        try:
            move = int(input("Choose position (1-9): ")) - 1
            if 0 <= move <= 8 and board[move] == " ":
                board[move] = "X"
                break
            else:
                print("Invalid move. Try again.")
        except:
            print("Enter a valid number.")


def minimax(board, depth, is_maximizing):

    if check_winner(board,"O"):
        return 1

    if check_winner(board,"X"):
        return -1

    if is_draw(board):
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth+1, False)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(board, depth+1, True)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score


def computer_move(board):

    best_score = -math.inf
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"


def play_game():

    board = [" "] * 9

    print("\nTic Tac Toe\n")

    print(" 1 │ 2 │ 3")
    print("───┼───┼───")
    print(" 4 │ 5 │ 6")
    print("───┼───┼───")
    print(" 7 │ 8 │ 9")

    print_board(board)

    while True:

        player_move(board)
        print_board(board)

        if check_winner(board,"X"):
            print("You Win!")
            break

        if is_draw(board):
            print("It's a Draw!")
            break

        computer_move(board)
        print_board(board)

        if check_winner(board,"O"):
            print("Computer Wins!")
            break

        if is_draw(board):
            print("It's a Draw!")
            break


while True:

    play_game()

    again = input("Play again? (y/n): ").lower()

    if again != "y":
        print("Thanks for playing!")
        break
