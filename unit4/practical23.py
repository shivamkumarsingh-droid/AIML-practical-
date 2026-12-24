def print_board(board):
    for i in range(0, 9, 3):
        print(board[i:i+3])


def winner(board):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != '-':
            return board[a]

    return None


def minimax(board, is_max):

    result = winner(board)

    if result == 'X':
        return 1

    if result == 'O':
        return -1

    if '-' not in board:
        return 0

    if is_max:
        best = -float('inf')

        for i in range(9):
            if board[i] == '-':
                board[i] = 'X'
                best = max(best, minimax(board, False))
                board[i] = '-'

        return best

    else:
        best = float('inf')

        for i in range(9):
            if board[i] == '-':
                board[i] = 'O'
                best = min(best, minimax(board, True))
                board[i] = '-'

        return best


def best_move(board):

    best_score = -float('inf')
    move = -1

    for i in range(9):
        if board[i] == '-':
            board[i] = 'X'

            score = minimax(board, False)

            board[i] = '-'

            if score > best_score:
                best_score = score
                move = i

    return move


board = ['-'] * 9

print("Initial Board:")
print_board(board)

move = best_move(board)
board[move] = 'X'

print("\nAI Move:")
print_board(board)
