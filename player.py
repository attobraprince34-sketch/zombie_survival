"""
player.py
Le joueur : déplacement ZQSD/flèches, gestion des munitions/rechargement,
gestion de la vie avec un cooldown anti-dégâts en rafale.
"""

import pygame
from settings import (
    RAYON_JOUEUR, VITESSE_JOUEUR, VIE_MAX_JOUEUR,
    CADENCE_TIR, MUNITIONS_MAX, TEMPS_RECHARGEMENT,
    COOLDOWN_DEGATS_JOUEUR, COULEUR_JOUEUR,
    LARGEUR_MONDE, HAUTEUR_MONDE,
)


class Joueur(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((RAYON_JOUEUR * 2, RAYON_JOUEUR * 2), pygame.SRCALPHA)
        pygame.draw.circle(self.image, COULEUR_JOUEUR, (RAYON_JOUEUR, RAYON_JOUEUR), RAYON_JOUEUR)
        pygame.draw.circle(self.image, (20, 70, 40), (RAYON_JOUEUR, RAYON_JOUEUR), RAYON_JOUEUR, 3)
        self.rect = self.image.get_rect(center=(x, y))

        # Position flottante = source de vérité (le Rect ne stocke que des entiers, cf. chapitre 5)
        self.pos = pygame.math.Vector2(x, y)

        self.vie = VIE_MAX_JOUEUR
        self.munitions = MUNITIONS_MAX
        self.en_rechargement = False
        self.temps_rechargement_restant = 0.0
        self.cooldown_tir = 0.0
        self.cooldown_degats = 0.0

    def gerer_deplacement(self, dt, touches):
        direction = pygame.math.Vector2(0, 0)
        if touches[pygame.K_w] or touches[pygame.K_UP]:
            direction.y -= 1
        if touches[pygame.K_s] or touches[pygame.K_DOWN]:
            direction.y += 1
        if touches[pygame.K_a] or touches[pygame.K_LEFT]:
            direction.x -= 1
        if touches[pygame.K_d] or touches[pygame.K_RIGHT]:
            direction.x += 1

        if direction.length_squared() > 0:
            direction = direction.normalize()  # évite d'aller plus vite en diagonale (chapitre 9)

        self.pos += direction * VITESSE_JOUEUR * dt

        # on ne sort jamais des limites du monde
        self.pos.x = max(RAYON_JOUEUR, min(self.pos.x, LARGEUR_MONDE - RAYON_JOUEUR))
        self.pos.y = max(RAYON_JOUEUR, min(self.pos.y, HAUTEUR_MONDE - RAYON_JOUEUR))
        self.rect.center = (round(self.pos.x), round(self.pos.y))

    def update(self, dt):
        if self.cooldown_tir > 0:
            self.cooldown_tir -= dt
        if self.cooldown_degats > 0:
            self.cooldown_degats -= dt

        if self.en_rechargement:
            self.temps_rechargement_restant -= dt
            if self.temps_rechargement_restant <= 0:
                self.munitions = MUNITIONS_MAX
                self.en_rechargement = False

    def peut_tirer(self):
        return self.cooldown_tir <= 0 and self.munitions > 0 and not self.en_rechargement

    def tirer(self):
        self.munitions -= 1
        self.cooldown_tir = CADENCE_TIR
        if self.munitions <= 0:
            self.recharger()

    def recharger(self):
        if not self.en_rechargement and self.munitions < MUNITIONS_MAX:
            self.en_rechargement = True
            self.temps_rechargement_restant = TEMPS_RECHARGEMENT

    def subir_degats(self, degats):
        """Retourne True si les dégâts ont réellement été appliqués (utile pour déclencher un effet visuel)."""
        if self.cooldown_degats <= 0:
            self.vie -= degats
            self.cooldown_degats = COOLDOWN_DEGATS_JOUEUR
            return True
        return False

    def soigner(self, montant):
        self.vie = min(VIE_MAX_JOUEUR, self.vie + montant)

    def est_mort(self):
        return self.vie <= 0
