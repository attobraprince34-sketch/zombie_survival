"""
ui.py
Tout ce qui est dessiné par-dessus le jeu : barre de vie, munitions, score,
écran de menu, écran de pause, écran de game over.
Séparer l'UI du reste évite que la classe Jeu devienne un fourre-tout.
"""

import pygame
from settings import (
    LARGEUR_ECRAN, HAUTEUR_ECRAN, VIE_MAX_JOUEUR, MUNITIONS_MAX,
    BLANC, NOIR, ROUGE, VERT, JAUNE,
)


class UI:
    def __init__(self):
        self.police = pygame.font.Font(None, 28)
        self.police_moyenne = pygame.font.Font(None, 42)
        self.police_grande = pygame.font.Font(None, 68)

    # ---------- HUD pendant la partie ----------
    def dessiner_hud(self, ecran, joueur, vague, score):
        largeur_barre = 220
        ratio_vie = max(0, joueur.vie / VIE_MAX_JOUEUR)

        pygame.draw.rect(ecran, (60, 20, 20), (20, 20, largeur_barre, 24), border_radius=6)
        pygame.draw.rect(ecran, ROUGE if ratio_vie < 0.3 else VERT,
                          (20, 20, largeur_barre * ratio_vie, 24), border_radius=6)
        pygame.draw.rect(ecran, BLANC, (20, 20, largeur_barre, 24), 2, border_radius=6)
        texte_vie = self.police.render(f"{max(0, int(joueur.vie))}/{VIE_MAX_JOUEUR}", True, BLANC)
        ecran.blit(texte_vie, (largeur_barre + 32, 23))

        if joueur.en_rechargement:
            texte_munitions = self.police.render("RECHARGEMENT...", True, ROUGE)
        else:
            texte_munitions = self.police.render(f"Munitions : {joueur.munitions}/{MUNITIONS_MAX}", True, JAUNE)
        ecran.blit(texte_munitions, (20, 54))

        texte_score = self.police.render(f"Score : {score}", True, BLANC)
        ecran.blit(texte_score, (LARGEUR_ECRAN - texte_score.get_width() - 20, 20))
        texte_vague = self.police.render(f"Vague : {vague}", True, BLANC)
        ecran.blit(texte_vague, (LARGEUR_ECRAN - texte_vague.get_width() - 20, 50))

    def dessiner_annonce_vague(self, ecran, numero_vague, alpha):
        surface_texte = self.police_grande.render(f"VAGUE {numero_vague}", True, JAUNE)
        surface_texte.set_alpha(alpha)
        ecran.blit(surface_texte, surface_texte.get_rect(center=(LARGEUR_ECRAN // 2, 110)))

    # ---------- Écrans ----------
    def dessiner_menu(self, ecran, bouton_rect, survol):
        titre = self.police_grande.render("ZOMBIE SURVIVAL 2D", True, VERT)
        ecran.blit(titre, titre.get_rect(center=(LARGEUR_ECRAN // 2, 130)))

        lignes = [
            "ZQSD ou flèches pour se déplacer",
            "Clic gauche (maintenu) pour tirer en direction de la souris",
            "R pour recharger manuellement   -   P pour mettre en pause",
        ]
        for i, ligne in enumerate(lignes):
            texte = self.police.render(ligne, True, BLANC)
            ecran.blit(texte, texte.get_rect(center=(LARGEUR_ECRAN // 2, 200 + i * 28)))

        self._bouton(ecran, bouton_rect, survol, "JOUER")

    def dessiner_pause(self, ecran):
        overlay = pygame.Surface((LARGEUR_ECRAN, HAUTEUR_ECRAN), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        ecran.blit(overlay, (0, 0))
        texte = self.police_grande.render("PAUSE", True, BLANC)
        ecran.blit(texte, texte.get_rect(center=(LARGEUR_ECRAN // 2, HAUTEUR_ECRAN // 2 - 20)))
        sous_texte = self.police.render("Appuie sur P pour reprendre", True, BLANC)
        ecran.blit(sous_texte, sous_texte.get_rect(center=(LARGEUR_ECRAN // 2, HAUTEUR_ECRAN // 2 + 30)))

    def dessiner_gameover(self, ecran, score, vague, bouton_rect, survol):
        overlay = pygame.Surface((LARGEUR_ECRAN, HAUTEUR_ECRAN), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        ecran.blit(overlay, (0, 0))

        titre = self.police_grande.render("VOUS ÊTES MORT", True, ROUGE)
        ecran.blit(titre, titre.get_rect(center=(LARGEUR_ECRAN // 2, 170)))
        texte_score = self.police_moyenne.render(f"Score final : {score}", True, BLANC)
        ecran.blit(texte_score, texte_score.get_rect(center=(LARGEUR_ECRAN // 2, 240)))
        texte_vague = self.police.render(f"Vague atteinte : {vague}", True, BLANC)
        ecran.blit(texte_vague, texte_vague.get_rect(center=(LARGEUR_ECRAN // 2, 280)))

        self._bouton(ecran, bouton_rect, survol, "REJOUER")

    def _bouton(self, ecran, rect, survol, texte):
        couleur = (100, 230, 140) if survol else (60, 170, 100)
        pygame.draw.rect(ecran, couleur, rect, border_radius=10)
        pygame.draw.rect(ecran, BLANC, rect, 2, border_radius=10)
        surface_texte = self.police_moyenne.render(texte, True, NOIR)
        ecran.blit(surface_texte, surface_texte.get_rect(center=rect.center))
