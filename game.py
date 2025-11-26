# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 21:01:38 2025

@author: amand
"""

import pygame
import random
from settings import LARGURA, ALTURA, background, boat_img, fish_small_img, fish_big_img, trash_img

clock = pygame.time.Clock()
TELA = pygame.display.set_mode((LARGURA, ALTURA))

class SeaObject:
    """
    Classe para todos os objetos que ficam dentro do mar (peixes e lixos).

    Atributos:
        image_original (pygame.Surface): imagem original do objeto.
        image (pygame.Surface): imagem que será usada.
        rect (pygame.Rect): posição e tamanho do objeto na tela.
        speed (int): velocidade que o objeto se move horizontalmente.
    """
    def __init__(self, image, x, y, speed):
        self.image_original = image
        self.image = image
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed

    def move(self):
        """Move o objeto horizontalmente e inverte a imagem se mudar de direção."""
        self.rect.x += self.speed

        # Teletransporta para o outro lado se sair da tela.
        if self.rect.right < 0:
            self.rect.left = LARGURA
        elif self.rect.left > LARGURA:
            self.rect.right = 0

        # Inverte a imagem se estiver indo para a esquerda.
        if self.speed < 0:
            self.image = pygame.transform.flip(self.image_original, True, False)
        else:
            self.image = self.image_original

    def draw(self):
        """Desenha o objeto na tela."""
        TELA.blit(self.image, self.rect)


class FishSmall(SeaObject):
    """Peixe pequeno. Pontuação menor."""
    def __init__(self):
        super().__init__(
            fish_small_img,
            random.randint(0, LARGURA),
            random.randint(350, 550),
            random.choice([-3, 3])
        )
        self.points = 10
        self.weight = 0


class FishBig(SeaObject):
    """Peixe grande. Vale mais pontos, mas sobe mais devagar por ser mais pesado."""
    def __init__(self):
        super().__init__(
            fish_big_img,
            random.randint(0, LARGURA),
            random.randint(350, 550),
            random.choice([-2, 2])
        )
        self.points = 30
        self.weight = 2


class Trash(SeaObject):
    """Lixo que dá pontuação negativa."""
    def __init__(self):
        super().__init__(
            trash_img,
            random.randint(0, LARGURA),
            random.randint(350, 550),
            random.choice([-2, 2])
        )
        self.points = -15
        self.weight = 0


class FishingLine:
    """
    Classe que controla a linha da vara de pesca.

    Atributos:
        start_x (int): ponto inicial da linha no eixo X (onde o barco está).
        start_y (int): ponto inicial da linha no eixo Y.
        tip_y (int): posição atual da ponta da linha.
        state (str): "idle", "down" ou "up".
        caught (SeaObject ou None): objeto fisgado.
    """
    def __init__(self, x, y):
        self.start_x = x
        self.start_y = y
        self.tip_y = y
        self.state = "idle"
        self.caught = None

    def cast(self):
        """Inicia o movimento da linha para baixo."""
        if self.state == "idle":
            self.state = "down"

    def update(self):
        """
        Atualiza o movimento da linha.
        Retorna o objeto fisgado ao chegar no barco.
        """
        if self.state == "down":
            self.tip_y += 5
            if self.tip_y > ALTURA - 30:
                self.state = "up"

        elif self.state == "up":
            # Se pegou peixe grande, sobe mais devagar.
            speed = 5
            if self.caught:
                speed = max(2, 5 - self.caught.weight)
                self.caught.rect.centerx = self.start_x
                self.caught.rect.top = self.tip_y

            self.tip_y -= speed

            if self.tip_y <= self.start_y:
                self.state = "idle"
                item = self.caught
                self.caught = None
                return item
        return None

    def draw(self):
        """Desenha a linha no jogo."""
        pygame.draw.line(TELA, (255, 255, 255), (self.start_x, self.start_y), (self.start_x, self.tip_y), 2)


class FishingGame:
    """Classe principal que controla o jogo."""
    def __init__(self):
        self.boat_x = LARGURA // 2
        self.boat_y = 150
        self.line = FishingLine(self.boat_x, self.boat_y + 50)
        self.objects = []
        self.score = 0
        self.spawn_objects()

    def spawn_objects(self):
        """Cria os peixes e lixos no mar."""
        for _ in range(4):
            self.objects.append(FishSmall())
        for _ in range(2):
            self.objects.append(FishBig())
        for _ in range(3):
            self.objects.append(Trash())

    def update(self):
        """Atualiza o estado do jogo (objetos, linha e pontuação)."""
        for obj in self.objects:
            obj.move()

        caught_item = self.line.update()
        if caught_item:
            self.score += caught_item.points
            self.objects.remove(caught_item)

        # Verifica se a ponta da linha tocou algum objeto.
        if self.line.state == "down" and not self.line.caught:
            tip_rect = pygame.Rect(self.line.start_x - 2, self.line.tip_y, 4, 4)
            for obj in self.objects:
                if tip_rect.colliderect(obj.rect):
                    self.line.caught = obj
                    self.line.state = "up"
                    break

        # Se lixo encostar na linha enquanto sobe, o peixe escapa.
        if self.line.state == "up" and self.line.caught and isinstance(self.line.caught, (FishSmall, FishBig)):
            line_rect = pygame.Rect(self.line.start_x - 1, self.line.tip_y, 2, self.boat_y + 50 - self.line.tip_y)
            for obj in self.objects:
                if isinstance(obj, Trash) and obj.rect.colliderect(line_rect):
                    self.line.caught = None
                    break

    def draw(self):
        """Desenha o cenário e pontuação."""
        TELA.blit(background, (0, 0))
        TELA.blit(boat_img, (self.boat_x - 100, self.boat_y - 60))
        self.line.draw()
        for obj in self.objects:
            obj.draw()

        font = pygame.font.SysFont(None, 32)
        score_text = font.render(f"Pontuação: {self.score}", True, (255, 255, 255))
        TELA.blit(score_text, (10, 10))

    def restart(self):
        """Reinicia o jogo."""
        self.__init__()