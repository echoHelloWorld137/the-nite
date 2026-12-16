import chess

board = chess.Board()

print(board)

if board.is_stalemate():
    print("stalemate")
elif board.is_checkmate():
    print("checkmate")