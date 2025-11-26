#!/usr/bin/env python3
"""
Simulation de combat entre un Magicien Blanc et un Roi-Sorcier.
Inspiré de l'univers du Seigneur des Anneaux de J.R.R. Tolkien.

Digital Campus - B3 DEV - Evaluation Python
"""

import sys
import os

# Ajouter le répertoire courant au path pour les imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from models.magicien import Magicien
from models.roi_sorcier import RoiSorcier
from engine.combat import Combat


def main() -> None:
    """Point d'entrée principal du programme."""
    # Création des personnages
    gandalf = Magicien("Gandalf le Blanc")
    roi_sorcier = RoiSorcier("Roi-Sorcier d'Angmar")

    # Création et lancement du combat
    combat = Combat(gandalf, roi_sorcier)
    vainqueur = combat.lancer()

    # Message de fin
    print(f"Le combat s'est terminé après {combat.tour_actuel} tours.")
    print(f"Vainqueur: {vainqueur.icone} {vainqueur.nom}")
    print(f"Expérience finale: {vainqueur.experience} XP")


if __name__ == "__main__":
    main()
