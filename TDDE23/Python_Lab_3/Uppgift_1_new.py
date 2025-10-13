def new_board():
    return dict()

board1 = new_board()

def is_free(board, x_pos, y_pos):
    return not (x_pos, y_pos) in board #inverts the value since we want to return true if its empty not if it has a value

def place_piece(board, x_pos, y_pos, player):
    if is_free(board, x_pos, y_pos):
        board[(x_pos, y_pos)] = player
        return True
    return False

def remove_piece(board, x_pos, y_pos):
    if not is_free(board, x_pos, y_pos):
        board.pop((x_pos, y_pos))
        return True
    return False


def count(board, rowOrColumn, n, player):
    count = 0
    if rowOrColumn == "row":
        for key in board:
            if key[1] == n and board[key] == player:
                count += 1
    elif rowOrColumn == "column":
         for key in board:
            if key[0] == n and board[key] == player:
                count += 1
    return count

def get_piece(board, x_pos, y_pos):
    if not is_free(board, x_pos, y_pos):
        return board[(x_pos, y_pos)]
    return False


def move_piece(board, x_pos, y_pos, new_x, new_y):
    if not is_free(board, x_pos, y_pos) and is_free(board, new_x, new_y):
        board[(new_x, new_y)] = board[(x_pos, y_pos)]
        board.pop((x_pos, y_pos))

def nearest_piece(board, x_pos, y_pos):
    nearest = None
    distance = 99999999
    for key in board:
        if  nearest == None:
            nearest = key
            distance = (abs(key[0] - x_pos))^2 + abs((key[1] - y_pos))^2
        else:
            if (abs(key[0] - x_pos))^2 + abs((key[1] - y_pos))^2 < distance:
                nearest = key
                distance = (abs(key[0] - x_pos))^2 + abs((key[1] - y_pos))^2
    return nearest

print(is_free(board1, 1, 1))
board1[(1, 1)] = "player1"
print(is_free(board1, 1, 1))
place_piece(board1, 2, 2, "player1")
print(board1)
place_piece(board1, 2, 2, "player2")
place_piece(board1, 2, 3, "player2")
print(board1)
move_piece(board1, 2, 2, 100, 500)
print(board1)
print(get_piece(board1, 100, 500))
##remove_piece(board1, 100, 500)
print(board1)
print(nearest_piece(board1, 1000, 4))
print(count(board1, "column", 2, "player2"))