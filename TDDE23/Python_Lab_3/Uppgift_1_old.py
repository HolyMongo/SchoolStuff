def new_board():
    return list()

board = new_board()

def is_free(board, x_pos, y_pos):
    if len(board) != 0:
        for i in range(len(board)):
            if board[i]["x"] == x_pos and board[i]["y"] == y_pos:
                     return False
    return True
        
def place_piece(board, x_pos, y_pos, player):
     if is_free(board, x_pos, y_pos):
          board.append({"x": x_pos, "y": y_pos, "player": player})
          return True
     return False
     
def remove_piece(board, x_pos, y_pos):
     if not is_free(board, x_pos, y_pos):
          for i in board:
               if i["x"] == x_pos and i["y"] == y_pos:
                    board.remove(i)
                    return True
     return False

def count(board, rowOrColumn, n, player):
     count = 0
     if rowOrColumn == "row":
          for i in board:
            if i["y"] == n and i["player"] == player:
                 count += 1
          return count
     elif rowOrColumn == "column":
          for i in board:
            if i["x"] == n and i["player"] == player:
                 count += 1
          return count
     else:
          print("please specify eitehr \"row\" or \"column\"")


def get_piece(board, x_pos, y_pos):
     if not is_free(board, x_pos, y_pos):
          for i in board:
               if i["x"] == x_pos and i["y"] == y_pos:
                    print(i["player"])
          #player = any(ele["x"] == x_pos and ele["y"] == y_pos for ele in board)
          #print(player["player"])
     return

def nearest_piece():
     return

def move_piece(board, x_pos, y_pos, new_x_pos, new_y_pos):
     if not is_free(board, x_pos, y_pos):
           for i in board:
               if i["x"] == x_pos and i["y"] == y_pos:
                    print(i["player"])
          #board[board.index((x_pos, y_pos))] = new_x_pos, new_y_pos, board[board.index((x_pos, y_pos))]["player"]
        #   board[board.index({x_pos, y_pos})]["x"] = new_x_pos
        #   board[board.index((new_x_pos, y_pos))]["y"] = new_y_pos
     return

place_piece(board, 1, 1, "player1")
get_piece(board, 1, 1)
#move_piece(board, 1, 1, 2, 2)