from models.personnage import Personnage
from models.frappe import Frappe


class RoiSorcier(Personnage):
    """Représente le Roi-Sorcier d'Angmar."""

    def __init__(self, nom: str = "Roi-Sorcier d'Angmar"):
        frappes = [
            Frappe(
                nom="Souffle Noir",
                force=10,
                gain_experience=2,
                icone="💀"
            ),
            Frappe(
                nom="Lame Maudite",
                force=14,
                gain_experience=3,
                icone="🗡️"
            ),
            Frappe(
                nom="Cri des Nazgûl",
                force=16,
                gain_experience=3,
                icone="👻"
            ),
        ]
        super().__init__(nom=nom, frappes=frappes, icone="👑")
        self.tour = "joueur2"

    def get_titre(self) -> str:
        return f"Le Seigneur des Nazgûl, {self._nom}"
