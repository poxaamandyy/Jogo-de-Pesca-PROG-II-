# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 21:21:31 2025

@author: amand
"""

import pygame
from game import FishingGame, clock
from settings import FPS

def main():
    """Função principal que mantém o jogo rodando."""
    game = FishingGame()
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game.line.cast()
                elif event.key == pygame.K_r:
                    game.restart()

        game.update()
        game.draw()
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
