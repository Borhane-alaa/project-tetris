def check_collision(board, piece, offset):
    """Check if the piece collides with the board or other pieces."""
    for y, row in enumerate(piece.shape):
        for x, cell in enumerate(row):
            if cell:
                board_x = x + offset[0]
                board_y = y + offset[1]
                if board_x < 0 or board_x >= len(board[0]) or board_y >= len(board):
                    return True
                if board_y >= 0 and board[board_y][board_x]:
                    return True
    return False

def rotate_piece(piece):
    """Rotate the piece 90 degrees clockwise."""
    return [list(row) for row in zip(*piece[::-1])]

def generate_random_piece():
    """Generate a random Tetris piece."""
    import random
    pieces = [IPiece(), JPiece(), LPiece(), OPiece(), SPiece(), TPiece(), ZPiece()]
    return random.choice(pieces)