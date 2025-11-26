from models.personnage import Personnage
from models.frappe import Frappe


class Magicien(Personnage):
    """Représente le Magicien Blanc (inspiré de Gandalf)."""

    def __init__(self, nom: str = "Gandalf"):
        frappes = [
            Frappe(
                nom="Éclair de Lumière",
                force=12,
                gain_experience=2,
                icone="⚡"
            ),
            Frappe(
                nom="Coup de Bâton",
                force=8,
                gain_experience=1,
                icone="🪄"
            ),
            Frappe(
                nom="Flamme d'Anor",
                force=18,
                gain_experience=4,
                icone="🔥"
            ),
        ]
        super().__init__(nom=nom, frappes=frappes, icone="🧙")
        self.tour = "joueur1"

    def get_titre(self) -> str:
        return f"Le Magicien Blanc {self._nom}"
