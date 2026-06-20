"""
powerup.py
Un power-up apparaît parfois quand un zombie meurt, reste un temps limité
au sol, et disparaît tout seul si le joueur ne le ramasse pas (comme dans
la plupart des survival shooters).
"""

import pygame
from settings import VERT, DUREE_VIE_POWERUP

COULEUR_MUNITIONS = (80, 160, 230)


class PowerUp(pygame.sprite.Sprite):
    def __init__(self, x, y, type_powerup):
        super().__init__()
        self.type_powerup = type_powerup  # "vie" ou "munitions"
        couleur = VERT if type_powerup == "vie" else COULEUR_MUNITIONS

        self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
        pygame.draw.rect(self.image, couleur, (0, 0, 20, 20), border_radius=4)
        pygame.draw.rect(self.image, (255, 255, 255), (0, 0, 20, 20), 2, border_radius=4)
        self.rect = self.image.get_rect(center=(x, y))

        self.duree_vie = DUREE_VIE_POWERUP

    def update(self, dt):
        self.duree_vie -= dt
        if self.duree_vie <= 0:
            self.kill()
