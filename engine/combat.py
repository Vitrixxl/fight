import time
from typing import Tuple

from models.personnage import Personnage
from utils.display import Display


class Combat:
    """Moteur de combat gérant l'affrontement entre deux personnages."""

    DELAI_ACTION = 0.8  # Délai entre les actions pour la lisibilité

    def __init__(self, joueur1: Personnage, joueur2: Personnage):
        if not isinstance(joueur1, Personnage) or not isinstance(joueur2, Personnage):
            raise ValueError("Les deux combattants doivent être des Personnages")

        self._joueur1 = joueur1
        self._joueur2 = joueur2
        self._tour_actuel = 0
        self._combat_termine = False
        self._vainqueur = None

    @property
    def joueur1(self) -> Personnage:
        return self._joueur1

    @property
    def joueur2(self) -> Personnage:
        return self._joueur2

    @property
    def tour_actuel(self) -> int:
        return self._tour_actuel

    @property
    def combat_termine(self) -> bool:
        return self._combat_termine

    @property
    def vainqueur(self) -> Personnage:
        return self._vainqueur

    def _afficher_presentation(self) -> None:
        """Affiche la présentation des combattants."""
        Display.intro()
        Display.titre("LES COMBATTANTS")

        Display.presentation_personnage(
            self._joueur1.icone,
            self._joueur1.get_titre(),
            self._joueur1.frappes
        )

        print("                    ⚔️  VS  ⚔️")
        print()

        Display.presentation_personnage(
            self._joueur2.icone,
            self._joueur2.get_titre(),
            self._joueur2.frappes
        )

        Display.separateur()
        time.sleep(1)

    def _afficher_statuts(self) -> None:
        """Affiche le statut des deux joueurs."""
        Display.statut(
            self._joueur1.icone,
            self._joueur1.nom,
            self._joueur1.vie_restante,
            self._joueur1.vie,
            self._joueur1.experience
        )
        Display.statut(
            self._joueur2.icone,
            self._joueur2.nom,
            self._joueur2.vie_restante,
            self._joueur2.vie,
            self._joueur2.experience
        )

    def _executer_attaque(self, attaquant: Personnage, defenseur: Personnage) -> None:
        """Exécute une attaque d'un personnage sur un autre."""
        frappe = attaquant.choisir_frappe()

        Display.attaque(
            attaquant.nom,
            attaquant.icone,
            defenseur.nom,
            frappe.nom,
            frappe.icone
        )

        time.sleep(self.DELAI_ACTION / 2)

        resultat = attaquant.frappe(defenseur, frappe)

        if resultat["esquive"]:
            Display.esquive(defenseur.nom, defenseur.icone)
        else:
            Display.degats(defenseur.nom, resultat["degats_infliges"])

        time.sleep(self.DELAI_ACTION / 2)

    def _verifier_fin_combat(self) -> bool:
        """Vérifie si le combat est terminé."""
        if not self._joueur1.est_vivant:
            self._combat_termine = True
            self._vainqueur = self._joueur2
            return True
        if not self._joueur2.est_vivant:
            self._combat_termine = True
            self._vainqueur = self._joueur1
            return True
        return False

    def _executer_tour(self) -> None:
        """Exécute un tour complet (les deux joueurs attaquent)."""
        self._tour_actuel += 1
        Display.tour_header(self._tour_actuel)

        # Joueur 1 attaque
        self._executer_attaque(self._joueur1, self._joueur2)

        if self._verifier_fin_combat():
            self._afficher_statuts()
            return

        time.sleep(self.DELAI_ACTION)

        # Joueur 2 attaque
        self._executer_attaque(self._joueur2, self._joueur1)

        self._verifier_fin_combat()

        print()
        self._afficher_statuts()
        Display.separateur()

    def lancer(self) -> Personnage:
        """
        Lance le combat jusqu'à la victoire d'un des personnages.

        Returns:
            Le personnage vainqueur
        """
        self._afficher_presentation()

        Display.titre("QUE LE COMBAT COMMENCE!")
        time.sleep(1)

        while not self._combat_termine:
            self._executer_tour()
            time.sleep(self.DELAI_ACTION)

        # Afficher le vainqueur
        Display.victoire(
            self._vainqueur.icone,
            self._vainqueur.nom,
            self._vainqueur.get_titre()
        )

        return self._vainqueur
