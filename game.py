"""
game.py
La classe Jeu orchestre tout : la machine à états (menu/jeu/pause/gameover),
le système de vagues, les collisions, et le rendu. C'est volontairement le
fichier le plus long du projet, mais chaque méthode fait UNE seule chose
(principe de responsabilité unique) — c'est ce qui le rend lisible malgré
sa taille.
"""

import random
import sys

import pygame

from settings import (
    LARGEUR_ECRAN, HAUTEUR_ECRAN, FPS, TITRE,
    LARGEUR_MONDE, HAUTEUR_MONDE,
    COULEUR_FOND, COULEUR_GRILLE, ROUGE, JAUNE,
    DEGATS_BALLE, DEGATS_CONTACT_ZOMBIE, CHANCE_DROP_POWERUP, SOIN_POWERUP_VIE,
    MUNITIONS_MAX,
)
from camera import Camera
from player import Joueur
from zombie import Zombie
from bullet import Balle
from particle import creer_explosion
from powerup import PowerUp
from ui import UI


class Jeu:
    MENU, JOUER, PAUSE, GAMEOVER = "menu", "jouer", "pause", "gameover"

    def __init__(self):
        pygame.init()
        self.ecran = pygame.display.set_mode((LARGEUR_ECRAN, HAUTEUR_ECRAN))
        pygame.display.set_caption(TITRE)
        self.horloge = pygame.time.Clock()

        self.ui = UI()
        self.camera = Camera()

        self.etat = self.MENU
        self.en_cours = True

        self.bouton_jouer = pygame.Rect(LARGEUR_ECRAN // 2 - 110, 270, 220, 60)
        self.bouton_rejouer = pygame.Rect(LARGEUR_ECRAN // 2 - 110, 330, 220, 60)

    # ---------------------------------------------------------------
    # INITIALISATION D'UNE PARTIE
    # ---------------------------------------------------------------
    def nouvelle_partie(self):
        self.joueur = Joueur(LARGEUR_MONDE // 2, HAUTEUR_MONDE // 2)

        self.zombies = pygame.sprite.Group()
        self.balles = pygame.sprite.Group()
        self.particules = pygame.sprite.Group()
        self.powerups = pygame.sprite.Group()

        self.score = 0
        self.numero_vague = 0
        self.zombies_a_spawn = 0
        self.timer_spawn = 0.0
        self.intervalle_spawn = 0.8
        self.timer_annonce_vague = 0.0

        self.lancer_vague_suivante()

    def lancer_vague_suivante(self):
        self.numero_vague += 1
        self.zombies_a_spawn = 5 + self.numero_vague * 3
        self.intervalle_spawn = max(0.22, 0.8 - self.numero_vague * 0.04)
        self.timer_spawn = 0.0
        self.timer_annonce_vague = 2.2  # affiche "VAGUE X" pendant 2.2 secondes

    # ---------------------------------------------------------------
    # SPAWN DES ZOMBIES
    # ---------------------------------------------------------------
    def choisir_type_zombie(self):
        if self.numero_vague >= 3 and random.random() < 0.15:
            return "tank"
        if self.numero_vague >= 2 and random.random() < 0.30:
            return "rapide"
        return "normal"

    def faire_apparaitre_zombie(self):
        marge = 60
        cote = random.choice(["haut", "bas", "gauche", "droite"])
        if cote == "haut":
            x, y = random.uniform(0, LARGEUR_MONDE), -marge
        elif cote == "bas":
            x, y = random.uniform(0, LARGEUR_MONDE), HAUTEUR_MONDE + marge
        elif cote == "gauche":
            x, y = -marge, random.uniform(0, HAUTEUR_MONDE)
        else:
            x, y = LARGEUR_MONDE + marge, random.uniform(0, HAUTEUR_MONDE)

        self.zombies.add(Zombie(x, y, self.choisir_type_zombie()))

    # ---------------------------------------------------------------
    # ÉVÉNEMENTS
    # ---------------------------------------------------------------
    def gerer_evenements(self):
        souris_pos = pygame.mouse.get_pos()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.en_cours = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.en_cours = False
                if event.key == pygame.K_p:
                    if self.etat == self.JOUER:
                        self.etat = self.PAUSE
                    elif self.etat == self.PAUSE:
                        self.etat = self.JOUER
                if event.key == pygame.K_r and self.etat == self.JOUER:
                    self.joueur.recharger()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if self.etat == self.MENU and self.bouton_jouer.collidepoint(souris_pos):
                    self.nouvelle_partie()
                    self.etat = self.JOUER
                elif self.etat == self.GAMEOVER and self.bouton_rejouer.collidepoint(souris_pos):
                    self.nouvelle_partie()
                    self.etat = self.JOUER

    # ---------------------------------------------------------------
    # LOGIQUE DE TIR
    # ---------------------------------------------------------------
    def tirer_si_demande(self):
        clic_gauche_maintenu = pygame.mouse.get_pressed()[0]
        if clic_gauche_maintenu and self.joueur.peut_tirer():
            position_souris_monde = self.camera.ecran_vers_monde(pygame.mouse.get_pos())
            direction = position_souris_monde - self.joueur.pos
            if direction.length_squared() > 0:
                direction = direction.normalize()
                self.balles.add(Balle(self.joueur.pos.x, self.joueur.pos.y, direction))
                self.joueur.tirer()

    # ---------------------------------------------------------------
    # COLLISIONS
    # ---------------------------------------------------------------
    def gerer_collisions(self):
        # Balles -> Zombies
        for balle in list(self.balles):
            for zombie in list(self.zombies):
                if balle.rect.colliderect(zombie.rect):
                    balle.kill()
                    creer_explosion(zombie.rect.centerx, zombie.rect.centery, ROUGE, self.particules, 6)
                    if zombie.subir_degats(DEGATS_BALLE):
                        self.score += zombie.score_valeur
                        creer_explosion(zombie.rect.centerx, zombie.rect.centery, ROUGE, self.particules, 18)
                        if random.random() < CHANCE_DROP_POWERUP:
                            type_powerup = random.choice(["vie", "munitions"])
                            self.powerups.add(PowerUp(zombie.rect.centerx, zombie.rect.centery, type_powerup))
                        zombie.kill()
                    break  # une balle ne traverse pas plusieurs zombies

        # Zombies -> Joueur
        for zombie in self.zombies:
            if zombie.rect.colliderect(self.joueur.rect):
                if self.joueur.subir_degats(DEGATS_CONTACT_ZOMBIE):
                    creer_explosion(self.joueur.rect.centerx, self.joueur.rect.centery, ROUGE, self.particules, 10)

        # Power-ups -> Joueur
        for powerup in list(self.powerups):
            if powerup.rect.colliderect(self.joueur.rect):
                if powerup.type_powerup == "vie":
                    self.joueur.soigner(SOIN_POWERUP_VIE)
                else:
                    self.joueur.munitions = MUNITIONS_MAX
                    self.joueur.en_rechargement = False
                powerup.kill()

    # ---------------------------------------------------------------
    # MISE À JOUR GÉNÉRALE (un seul tour de logique, état JOUER)
    # ---------------------------------------------------------------
    def maj_jeu(self, dt):
        touches = pygame.key.get_pressed()
        self.joueur.gerer_deplacement(dt, touches)
        self.joueur.update(dt)
        self.tirer_si_demande()

        self.balles.update(dt)
        self.particules.update(dt)
        self.powerups.update(dt)

        if self.zombies_a_spawn > 0:
            self.timer_spawn -= dt
            if self.timer_spawn <= 0:
                self.faire_apparaitre_zombie()
                self.zombies_a_spawn -= 1
                self.timer_spawn = self.intervalle_spawn

        for zombie in self.zombies:
            zombie.update(dt, self.joueur.pos)

        self.gerer_collisions()

        if self.timer_annonce_vague > 0:
            self.timer_annonce_vague -= dt

        if self.zombies_a_spawn == 0 and len(self.zombies) == 0:
            self.lancer_vague_suivante()

        self.camera.maj(self.joueur.rect)

        if self.joueur.est_mort():
            self.etat = self.GAMEOVER

    # ---------------------------------------------------------------
    # AFFICHAGE
    # ---------------------------------------------------------------
    def dessiner_sol(self):
        self.ecran.fill(COULEUR_FOND)
        taille_case = 80
        decalage_x = int(self.camera.decalage.x) % taille_case
        decalage_y = int(self.camera.decalage.y) % taille_case
        for x in range(-decalage_x, LARGEUR_ECRAN, taille_case):
            pygame.draw.line(self.ecran, COULEUR_GRILLE, (x, 0), (x, HAUTEUR_ECRAN))
        for y in range(-decalage_y, HAUTEUR_ECRAN, taille_case):
            pygame.draw.line(self.ecran, COULEUR_GRILLE, (0, y), (LARGEUR_ECRAN, y))

    def dessiner_visee(self):
        """Petite ligne qui part du joueur vers la souris, pour donner un retour visuel de visée."""
        centre_joueur_ecran = self.camera.appliquer(self.joueur.rect).center
        souris_pos = pygame.mouse.get_pos()
        direction = pygame.math.Vector2(souris_pos) - pygame.math.Vector2(centre_joueur_ecran)
        if direction.length_squared() > 0:
            direction = direction.normalize()
            bout = (centre_joueur_ecran[0] + direction.x * 26, centre_joueur_ecran[1] + direction.y * 26)
            pygame.draw.line(self.ecran, JAUNE, centre_joueur_ecran, bout, 3)

    def dessiner_jeu(self):
        self.dessiner_sol()

        for zombie in self.zombies:
            position_ecran = self.camera.appliquer(zombie.rect)
            self.ecran.blit(zombie.image, position_ecran)
            if zombie.vie < zombie.vie_max:
                ratio = max(0, zombie.vie / zombie.vie_max)
                pygame.draw.rect(self.ecran, (60, 20, 20),
                                  (position_ecran.x, position_ecran.y - 8, zombie.rect.width, 5))
                pygame.draw.rect(self.ecran, (90, 220, 120),
                                  (position_ecran.x, position_ecran.y - 8, zombie.rect.width * ratio, 5))

        for balle in self.balles:
            self.ecran.blit(balle.image, self.camera.appliquer(balle.rect))
        for powerup in self.powerups:
            self.ecran.blit(powerup.image, self.camera.appliquer(powerup.rect))
        for particule in self.particules:
            self.ecran.blit(particule.image, self.camera.appliquer(particule.rect))

        self.ecran.blit(self.joueur.image, self.camera.appliquer(self.joueur.rect))
        self.dessiner_visee()

        self.ui.dessiner_hud(self.ecran, self.joueur, self.numero_vague, self.score)
        if self.timer_annonce_vague > 0:
            alpha = min(255, int(self.timer_annonce_vague * 180))
            self.ui.dessiner_annonce_vague(self.ecran, self.numero_vague, alpha)

    # ---------------------------------------------------------------
    # BOUCLE PRINCIPALE
    # ---------------------------------------------------------------
    def boucle(self):
        while self.en_cours:
            dt = self.horloge.tick(FPS) / 1000
            dt = min(dt, 0.05)  # évite les "sauts" si la fenêtre est minimisée puis restaurée

            self.gerer_evenements()

            if self.etat == self.JOUER:
                self.maj_jeu(dt)

            souris_pos = pygame.mouse.get_pos()

            if self.etat == self.MENU:
                self.ecran.fill(COULEUR_FOND)
                self.ui.dessiner_menu(self.ecran, self.bouton_jouer, self.bouton_jouer.collidepoint(souris_pos))

            elif self.etat in (self.JOUER, self.PAUSE):
                self.dessiner_jeu()
                if self.etat == self.PAUSE:
                    self.ui.dessiner_pause(self.ecran)

            elif self.etat == self.GAMEOVER:
                self.dessiner_jeu()
                self.ui.dessiner_gameover(
                    self.ecran, self.score, self.numero_vague,
                    self.bouton_rejouer, self.bouton_rejouer.collidepoint(souris_pos)
                )

            pygame.display.flip()

        pygame.quit()
        sys.exit()
