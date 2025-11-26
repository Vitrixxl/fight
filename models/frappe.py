class Frappe:
    """Représente un type de frappe avec sa force et son gain d'expérience."""

    def __init__(self, nom: str, force: int, gain_experience: int, icone: str):
        self._nom = nom
        self._force = force
        self._gain_experience = gain_experience
        self._icone = icone

    @property
    def nom(self) -> str:
        return self._nom

    @nom.setter
    def nom(self, value: str) -> None:
        if not isinstance(value, str) or len(value) == 0:
            raise ValueError("Le nom doit être une chaîne non vide")
        self._nom = value

    @property
    def force(self) -> int:
        return self._force

    @force.setter
    def force(self, value: int) -> None:
        if not isinstance(value, int) or value < 0:
            raise ValueError("La force doit être un entier positif")
        self._force = value

    @property
    def gain_experience(self) -> int:
        return self._gain_experience

    @gain_experience.setter
    def gain_experience(self, value: int) -> None:
        if not isinstance(value, int) or value < 0:
            raise ValueError("Le gain d'expérience doit être un entier positif")
        self._gain_experience = value

    @property
    def icone(self) -> str:
        return self._icone

    @icone.setter
    def icone(self, value: str) -> None:
        if not isinstance(value, str):
            raise ValueError("L'icône doit être une chaîne")
        self._icone = value

    def __repr__(self) -> str:
        return f"{self._icone} {self._nom} (Force: {self._force}, XP: +{self._gain_experience})"
