"""
bullet.py
Une balle se déplace en ligne droite dans une direction donnée (un Vector2 normalisé)
et se détruit elle-même quand elle a parcouru trop de distance ou sort du monde.
"""

import pygame
from settings import RAYON_BALLE, VITESSE_BALLE, PORTEE_BALLE, JAUNE, LARGEUR_MONDE, HAUTEUR_MONDE


class Balle(pygame.sprite.Sprite):
    def __init__(self, x, y, direction):
        super().__init__()
        self.image = pygame.Surface((RAYON_BALLE * 2, RAYON_BALLE * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, JAUNE, (RAYON_BALLE, RAYON_BALLE), RAYON_BALLE)
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.math.Vector2(x, y)
        self.direction = direction
        self.distance_parcourue = 0

    def update(self, dt):
        deplacement = self.direction * VITESSE_BALLE * dt
        self.pos += deplacement
        self.distance_parcourue += deplacement.length()
        self.rect.center = (round(self.pos.x), round(self.pos.y))

        hors_du_monde = (
            self.pos.x < 0 or self.pos.x > LARGEUR_MONDE or
            self.pos.y < 0 or self.pos.y > HAUTEUR_MONDE
        )
        if self.distance_parcourue > PORTEE_BALLE or hors_du_monde:
            self.kill()  # se retire automatiquement du Group (chapitre 17)
