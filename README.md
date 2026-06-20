# 🧟 Zombie Survival 2D

Un survival shooter en vue du dessus (top-down), réalisé avec **Pygame**, où le joueur affronte des vagues de zombies de plus en plus nombreuses et dangereuses. Le projet met en œuvre une architecture orientée objet propre, une caméra dynamique, un système de vagues, des power-ups et des effets de particules.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green)

---

## 🎮 Aperçu

- Vue du dessus, monde de jeu plus grand que l'écran (caméra qui suit le joueur)
- Vagues de zombies infinies, avec difficulté progressive
- 3 types d'ennemis aux comportements et statistiques différents
- Système de munitions et de rechargement
- Power-ups (vie / munitions) à ramasser au sol
- Effets de particules (impacts, morts)
- Menu, pause, et écran de game over avec score final

---

## 📦 Installation

Prérequis : **Python 3.10+**

```bash
git clone <url-du-depot>
cd zombie_survival
pip install pygame
```

## ▶️ Lancer le jeu

```bash
python main.py
```

---

## 🕹️ Contrôles

| Touche | Action |
|---|---|
| `Z` `Q` `S` `D` ou flèches directionnelles | Se déplacer |
| Clic gauche (maintenu) | Tirer en direction du curseur de la souris |
| `R` | Recharger manuellement |
| `P` | Mettre en pause / Reprendre |
| `Échap` | Quitter le jeu |

---

## 📜 Règles du jeu

- Des **vagues** de zombies apparaissent depuis les 4 bords de la carte et se dirigent en ligne directe vers le joueur.
- Chaque nouvelle vague est **plus nombreuse** et apparaît **plus rapidement** que la précédente.
- **Vague 1** : uniquement des zombies normaux.
- **Vague 2+** : des zombies **rapides** apparaissent (faible résistance, grande vitesse).
- **Vague 3+** : des zombies **tanks** apparaissent (très résistants, lents).
- Tuer un zombie a une chance (~18%) de faire apparaître un **power-up** au sol :
  - 🟩 **Vie** : restaure une partie de la santé du joueur
  - 🟦 **Munitions** : recharge instantanément l'arme
- Un power-up non ramassé disparaît après quelques secondes.
- Le contact avec un zombie infuge des dégâts, avec un court délai d'invulnérabilité entre deux touches subies (pour éviter une mort instantanée si plusieurs zombies touchent le joueur simultanément).
- La partie se termine lorsque la vie du joueur atteint 0. Le score final et la vague atteinte sont alors affichés.

---

## 🗂️ Architecture du projet

```
zombie_survival/
├── main.py          # Point d'entrée — ne contient quasiment aucune logique
├── settings.py      # Toutes les constantes d'équilibrage du jeu
├── game.py          # Classe Jeu : machine à états, vagues, collisions, boucle principale
├── camera.py        # Décalage caméra (le monde est plus grand que l'écran)
├── player.py        # Classe Joueur : mouvement, tir, vie, munitions
├── zombie.py        # Classe Zombie : 3 variantes (normal / rapide / tank)
├── bullet.py        # Classe Balle (projectile)
├── particle.py       # Particules à durée de vie limitée (effets de sang)
├── powerup.py         # Power-ups vie / munitions
├── ui.py              # HUD, menu, pause, écran de game over
└── README.md
```

### Principe de conception

Chaque fichier a **une seule responsabilité** :

- Besoin de changer l'équilibrage (vitesse, dégâts, vie max, cadence de tir...) ? → tout est dans `settings.py`, à un seul endroit.
- Besoin de changer le comportement ou les statistiques d'un zombie ? → tout est dans `zombie.py`.
- Besoin de changer l'apparence du HUD ou des menus ? → tout est dans `ui.py`.

`game.py` orchestre l'ensemble (états du jeu, spawn des vagues, détection des collisions, boucle principale) mais ne contient aucun détail d'implémentation des objets eux-mêmes — il se contente d'appeler leurs méthodes (`update`, `gerer_deplacement`, `subir_degats`...).

La position de chaque entité (joueur, zombies, balles) est exprimée en **coordonnées du monde**, jamais en coordonnées écran. La classe `Camera` est seule responsable de convertir ces coordonnées en position d'affichage au moment du rendu — ce qui permet un monde de jeu bien plus grand que la fenêtre, sans complexifier le reste du code.

---

## 🚀 Pistes d'amélioration

- [ ] Arme secondaire avec une cadence de tir différente (ex : clic droit pour un fusil à pompe à dégâts de zone)
- [ ] Zombie explosif infligeant des dégâts de zone à sa mort
- [ ] Sauvegarde du meilleur score dans un fichier JSON, persistante entre les sessions
- [ ] Remplacement des formes géométriques par de vrais sprites animés (spritesheet)
- [ ] Ajout de sons (tir, impact, mort de zombie, musique d'ambiance)
- [ ] Mini-carte affichant la position des zombies hors champ

---

## 📄 Licence

Projet libre d'utilisation à but pédagogique.