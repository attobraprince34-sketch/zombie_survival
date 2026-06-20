"""
settings.py
Toutes les constantes du jeu, centralisées ici.
Si tu veux changer l'équilibrage du jeu (vitesse, dégâts, vie...),
c'est ICI et nulle part ailleurs que tu dois modifier les valeurs.
"""

# ---------- FENÊTRE ----------
LARGEUR_ECRAN, HAUTEUR_ECRAN = 960, 600
FPS = 60
TITRE = "Zombie Survival 2D"

# ---------- MONDE ----------
# Le monde de jeu est plus grand que l'écran -> on a besoin d'une caméra (voir camera.py)
LARGEUR_MONDE, HAUTEUR_MONDE = 2400, 1500

# ---------- COULEURS ----------
COULEUR_FOND = (30, 33, 28)
COULEUR_GRILLE = (42, 46, 38)
BLANC = (255, 255, 255)
NOIR = (10, 10, 10)
ROUGE = (220, 60, 60)
VERT = (90, 220, 120)
JAUNE = (230, 200, 60)

COULEUR_JOUEUR = (70, 200, 120)
COULEUR_ZOMBIE_NORMAL = (150, 60, 60)
COULEUR_ZOMBIE_RAPIDE = (210, 140, 40)
COULEUR_ZOMBIE_TANK = (110, 50, 130)

# ---------- JOUEUR ----------
RAYON_JOUEUR = 16
VITESSE_JOUEUR = 220
VIE_MAX_JOUEUR = 100

CADENCE_TIR = 0.18          # secondes minimum entre deux tirs
MUNITIONS_MAX = 12
TEMPS_RECHARGEMENT = 1.4    # secondes

DEGATS_CONTACT_ZOMBIE = 10
COOLDOWN_DEGATS_JOUEUR = 0.6   # le joueur ne peut pas reprendre de dégâts plus d'une fois toutes les X secondes

# ---------- BALLES ----------
VITESSE_BALLE = 700
RAYON_BALLE = 4
DEGATS_BALLE = 25
PORTEE_BALLE = 900

# ---------- POWER-UPS ----------
CHANCE_DROP_POWERUP = 0.18     # 18% de chance qu'un zombie tué laisse un power-up
DUREE_VIE_POWERUP = 12.0
SOIN_POWERUP_VIE = 30
