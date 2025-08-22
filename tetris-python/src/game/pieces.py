class IPiece:
    def __init__(self):
        self.shape = [[1, 1, 1, 1]]
        self.position = [0, 3]  # Starting position (row, column)

    def rotate(self):
        self.shape = [[1] for _ in range(4)]  # Rotate to vertical

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class JPiece:
    def __init__(self):
        self.shape = [[1, 0, 0], [1, 1, 1]]
        self.position = [0, 3]

    def rotate(self):
        self.shape = [[0, 1], [0, 1], [1, 1]]  # Rotate to a different orientation

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class LPiece:
    def __init__(self):
        self.shape = [[0, 0, 1], [1, 1, 1]]
        self.position = [0, 3]

    def rotate(self):
        self.shape = [[1, 0], [1, 0], [1, 1]]  # Rotate to a different orientation

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class OPiece:
    def __init__(self):
        self.shape = [[1, 1], [1, 1]]
        self.position = [0, 3]

    def rotate(self):
        pass  # No rotation for square piece

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class SPiece:
    def __init__(self):
        self.shape = [[0, 1, 1], [1, 1, 0]]
        self.position = [0, 3]

    def rotate(self):
        self.shape = [[1, 1], [0, 1], [0, 1]]  # Rotate to a different orientation

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class TPiece:
    def __init__(self):
        self.shape = [[0, 1, 0], [1, 1, 1]]
        self.position = [0, 3]

    def rotate(self):
        self.shape = [[1, 0], [1, 1], [1, 0]]  # Rotate to a different orientation

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1


class ZPiece:
    def __init__(self):
        self.shape = [[1, 1, 0], [0, 1, 1]]
        self.position = [0, 3]

    def rotate(self):
        self.shape = [[0, 1], [1, 1], [1, 0]]  # Rotate to a different orientation

    def move(self, direction):
        if direction == 'left':
            self.position[1] -= 1
        elif direction == 'right':
            self.position[1] += 1
        elif direction == 'down':
            self.position[0] += 1