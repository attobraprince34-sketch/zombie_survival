"""
main.py
Point d'entrée. Volontairement minimaliste : toute la complexité est
déléguée à la classe Jeu (game.py). C'est le principe d'architecture
vu au chapitre 13 du cours.
"""

from game import Jeu

if __name__ == "__main__":
    jeu = Jeu()
    jeu.boucle()
