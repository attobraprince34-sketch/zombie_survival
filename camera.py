"""
camera.py
La caméra ne déplace AUCUN objet du jeu. Elle calcule juste un décalage
(offset) qui est soustrait à chaque position au moment du dessin.
Tous les objets du jeu (joueur, zombies, balles...) gardent des coordonnées
"monde", jamais des coordonnées "écran". C'est la distinction monde/écran
vue dans le cours (chapitre 16).
"""

import pygame
from settings import LARGEUR_ECRAN, HAUTEUR_ECRAN, LARGEUR_MONDE, HAUTEUR_MONDE


class Camera:
    def __init__(self):
        self.decalage = pygame.math.Vector2(0, 0)

    def maj(self, rect_cible):
        """Centre la caméra sur rect_cible (en général le joueur), bornée aux limites du monde."""
        x = rect_cible.centerx - LARGEUR_ECRAN // 2
        y = rect_cible.centery - HAUTEUR_ECRAN // 2
        x = max(0, min(x, LARGEUR_MONDE - LARGEUR_ECRAN))
        y = max(0, min(y, HAUTEUR_MONDE - HAUTEUR_ECRAN))
        self.decalage.x, self.decalage.y = x, y

    def appliquer(self, rect):
        """Convertit un Rect en coordonnées MONDE vers des coordonnées ÉCRAN."""
        return rect.move(-self.decalage.x, -self.decalage.y)

    def appliquer_point(self, point):
        return (point[0] - self.decalage.x, point[1] - self.decalage.y)

    def ecran_vers_monde(self, point_ecran):
        """Conversion inverse : utile pour viser avec la souris (chapitre 16, technique inverse)."""
        return pygame.math.Vector2(point_ecran[0] + self.decalage.x, point_ecran[1] + self.decalage.y)
