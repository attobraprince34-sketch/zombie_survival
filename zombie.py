"""
zombie.py
Trois types de zombies définis par un seul dictionnaire de données (TYPES).
Ajouter un quatrième type de zombie = ajouter une ligne dans ce dictionnaire,
rien d'autre à modifier ailleurs dans le fichier.
"""

import pygame
from settings import COULEUR_ZOMBIE_NORMAL, COULEUR_ZOMBIE_RAPIDE, COULEUR_ZOMBIE_TANK


class Zombie(pygame.sprite.Sprite):
    TYPES = {
        "normal": {"vitesse": 70, "vie": 50, "rayon": 15, "couleur": COULEUR_ZOMBIE_NORMAL, "score": 10},
        "rapide": {"vitesse": 135, "vie": 28, "rayon": 12, "couleur": COULEUR_ZOMBIE_RAPIDE, "score": 15},
        "tank": {"vitesse": 45, "vie": 160, "rayon": 23, "couleur": COULEUR_ZOMBIE_TANK, "score": 35},
    }

    def __init__(self, x, y, type_zombie="normal"):
        super().__init__()
        infos = self.TYPES[type_zombie]
        self.type_zombie = type_zombie
        self.vitesse = infos["vitesse"]
        self.vie = infos["vie"]
        self.vie_max = infos["vie"]
        self.rayon = infos["rayon"]
        self.score_valeur = infos["score"]

        self.image = pygame.Surface((self.rayon * 2, self.rayon * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, infos["couleur"], (self.rayon, self.rayon), self.rayon)
        pygame.draw.circle(self.image, (20, 20, 20), (self.rayon, self.rayon), self.rayon, 2)
        self.rect = self.image.get_rect(center=(x, y))
        self.pos = pygame.math.Vector2(x, y)

    def update(self, dt, pos_joueur):
        """IA volontairement simple : le zombie va toujours en ligne droite vers le joueur.
        C'est suffisant pour un jeu de survie où le nombre d'ennemis compense la simplicité de l'IA."""
        direction = pos_joueur - self.pos
        if direction.length_squared() > 0:
            direction = direction.normalize()
        self.pos += direction * self.vitesse * dt
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def subir_degats(self, degats):
        """Retourne True si le zombie meurt suite à ces dégâts."""
        self.vie -= degats
        return self.vie <= 0
