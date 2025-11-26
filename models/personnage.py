from abc import ABC, abstractmethod
from typing import List
import random

from models.frappe import Frappe


class Personnage(ABC):
    """Classe abstraite représentant un personnage du combat."""

    CHANCE_ESQUIVE = 0.2  # 20% de chance d'esquiver

    def __init__(self, nom: str, frappes: List[Frappe], icone: str):
        self._nom = nom
        self._vie = 100
        self._frappes = frappes
        self._experience = 0
        self._degats = 0
        self._icone = icone

    # --- Getters et Setters avec @property ---

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, value: str) -> None:
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Le nom doit être une chaîne non vide")
        self._nom = value

    @property
    def vie(self) -> int:
        return self._vie

    @vie.setter
    def vie(self, value: int) -> None:
        if not isinstance(value, int):
            raise ValueError("La vie doit être un entier")
        self._vie = max(0, value)

    @property
    def frappes(self) -> List[Frappe]:
        return self._frappes

    @frappes.setter
    def frappes(self, value: List[Frappe]) -> None:
        if not isinstance(value, list) or len(value) < 2:
            raise ValueError("Le personnage doit avoir au moins 2 frappes")
        if not all(isinstance(f, Frappe) for f in value):
            raise ValueError("Toutes les frappes doivent être de type Frappe")
        self._frappes = value

    @property
    def experience(self) -> int:
        return self._experience

    @experience.setter
    def experience(self, value: int) -> None:
        if not isinstance(value, int) or value < 0:
            raise ValueError("L'expérience doit être un entier positif")
        self._experience = value

    @property
    def degats(self) -> int:
        return self._degats

    @degats.setter
    def degats(self, value: int) -> None:
        if not isinstance(value, int) or value < 0:
            raise ValueError("Les dégâts doivent être un entier positif")
        self._degats = value

    @property
    def icone(self) -> str:
        return self._icone

    @icone.setter
    def icone(self, value: str) -> None:
        if not isinstance(value, str):
            raise ValueError("L'icône doit être une chaîne")
        self._icone = value

    @property
    def vie_restante(self) -> int:
        """Retourne la vie restante (vie - dégâts)."""
        return max(0, self._vie - self._degats)

    @property
    def est_vivant(self) -> bool:
        """Vérifie si le personnage est encore en vie."""
        return self._degats < self._vie

    # --- Méthodes de combat ---

    def frappe(self, cible: "Personnage", type_frappe: Frappe) -> dict:
        """
        Effectue une frappe sur la cible.

        Args:
            cible: Le personnage cible
            type_frappe: Le type de frappe à utiliser

        Returns:
            dict contenant les informations sur l'attaque
        """
        resultat = {
            "attaquant": self,
            "cible": cible,
            "frappe": type_frappe,
            "esquive": False,
            "degats_infliges": 0
        }

        if cible.esquive():
            resultat["esquive"] = True
            return resultat

        degats = cible.recoit_degat(self, type_frappe.force)
        self._experience += type_frappe.gain_experience
        resultat["degats_infliges"] = degats

        return resultat

    def esquive(self) -> bool:
        """
        Tente d'esquiver une attaque.

        Returns:
            True si l'esquive réussit, False sinon
        """
        return random.random() < self.CHANCE_ESQUIVE

    def recoit_degat(self, adversaire: "Personnage", force_frappe: int) -> int:
        """
        Reçoit des dégâts d'un adversaire.

        Args:
            adversaire: Le personnage qui inflige les dégâts
            force_frappe: La force de base de la frappe

        Returns:
            Le montant total de dégâts reçus
        """
        degats_totaux = force_frappe + adversaire.experience
        self._degats += degats_totaux
        return degats_totaux

    def choisir_frappe(self) -> Frappe:
        """Choisit une frappe aléatoirement parmi les frappes disponibles."""
        return random.choice(self._frappes)

    @abstractmethod
    def get_titre(self) -> str:
        """Retourne le titre complet du personnage."""
        pass

    def __repr__(self) -> str:
        return f"{self._icone} {self._nom} (Vie: {self.vie_restante}/{self._vie}, XP: {self._experience})"
