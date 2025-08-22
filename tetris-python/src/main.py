# main.py

import sys
import pygame
from game.tetris import Tetris

def main():
    pygame.init()
    screen = pygame.display.set_mode((300, 600))
    pygame.display.set_caption("Tetris")

    game = Tetris(screen)
    game.start_game()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            game.handle_input(event)

        game.update()
        game.draw()
        pygame.display.flip()
        pygame.time.delay(100)

if __name__ == "__main__":
    main()