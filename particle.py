"""
particle.py
Particules à durée de vie limitée (chapitre 17 du cours) : utilisées ici pour
simuler des éclats de sang lors des impacts et des morts de zombies.
"""

import random
import pygame


class Particule(pygame.sprite.Sprite):
    def __init__(self, x, y, couleur):
        super().__init__()
        taille = random.randint(2, 5)
        self.image = pygame.Surface((taille, taille), pygame.SRCALPHA)
        pygame.draw.circle(self.image, couleur, (taille // 2, taille // 2), taille // 2)
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.math.Vector2(x, y)

        angle = random.uniform(0, 360)
        vitesse_initiale = random.uniform(40, 180)
        self.vitesse_vec = pygame.math.Vector2(vitesse_initiale, 0).rotate(angle)
        self.duree_vie = random.uniform(0.3, 0.7)

    def update(self, dt):
        self.duree_vie -= dt
        if self.duree_vie <= 0:
            self.kill()
            return
        self.pos += self.vitesse_vec * dt
        self.vitesse_vec *= 0.9  # friction : la particule ralentit progressivement
        self.rect.center = (round(self.pos.x), round(self.pos.y))


def creer_explosion(x, y, couleur, groupe, nombre=10):
    """Ajoute 'nombre' particules à 'groupe', toutes centrées sur (x, y)."""
    for _ in range(nombre):
        groupe.add(Particule(x, y, couleur))
