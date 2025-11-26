# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 20:59:56 2025

@author: amand
"""

import pygame
import os

pygame.init()


LARGURA = 800
ALTURA = 600         
FPS = 60             

TELA = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Jogo de Pesca 🎣")
clock = pygame.time.Clock()

# IMAGENS

ASSETS = os.path.join(os.path.dirname(__file__), "assets")

background = pygame.transform.scale(
    pygame.image.load(os.path.join(ASSETS, "background.png")), (LARGURA, ALTURA)
)

boat_img = pygame.transform.scale(
    pygame.image.load(os.path.join(ASSETS, "boat.png")), (300, 200)
)

fish_small_img = pygame.transform.scale(
    pygame.image.load(os.path.join(ASSETS, "small_fish.png")), (50, 30)
)

fish_big_img = pygame.transform.scale(
    pygame.image.load(os.path.join(ASSETS, "big_fish.png")), (80, 50)
)

trash_img = pygame.transform.scale(
    pygame.image.load(os.path.join(ASSETS, "trash.png")), (40, 40)
)
