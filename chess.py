chess_board = [
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0],
]

chess_board[7][1] = "K"

print(chess_board[0])
print(chess_board[1])
print(chess_board[2])
print(chess_board[3])
print(chess_board[4])
print(chess_board[5])
print(chess_board[6])
print(chess_board[7])

while True:
    row = int(input("Enter row (0-7): "))
    column = int(input("Enter column (0-7): "))

    old_row = 0
    old_column = 0

    for i in range(8):
        for j in range(8):
            if chess_board[i][j] == "K":
                old_row = i
                old_column = j

    if abs(row - old_row) <= 1 and abs(column - old_column) <= 1 and (row != old_row or column != old_column) and row >= 0 and row <= 7 and column >= 0 and column <= 7:

        chess_board[old_row][old_column] = 0
        chess_board[row][column] = "K"

        print(chess_board[0])
        print(chess_board[1])
        print(chess_board[2])
        print(chess_board[3])
        print(chess_board[4])
        print(chess_board[5])
        print(chess_board[6])
        print(chess_board[7])

    else:
        print("Invalid move. The king can only move one square in any direction.")