from enum import Enum


class Couleur(Enum):
    """Codes ANSI pour les couleurs du terminal."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Couleurs de texte
    ROUGE = "\033[91m"
    VERT = "\033[92m"
    JAUNE = "\033[93m"
    BLEU = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BLANC = "\033[97m"
    GRIS = "\033[90m"

    # Couleurs de fond
    BG_ROUGE = "\033[41m"
    BG_VERT = "\033[42m"
    BG_JAUNE = "\033[43m"
    BG_BLEU = "\033[44m"


class Display:
    """Classe utilitaire pour l'affichage coloré dans le terminal."""

    LARGEUR = 60

    @staticmethod
    def colorier(texte: str, couleur: Couleur) -> str:
        """Applique une couleur à un texte."""
        return f"{couleur.value}{texte}{Couleur.RESET.value}"

    @staticmethod
    def gras(texte: str) -> str:
        """Rend le texte en gras."""
        return f"{Couleur.BOLD.value}{texte}{Couleur.RESET.value}"

    @classmethod
    def titre(cls, texte: str) -> None:
        """Affiche un titre encadré."""
        ligne = "═" * cls.LARGEUR
        print()
        print(cls.colorier(f"╔{ligne}╗", Couleur.JAUNE))
        texte_centre = texte.center(cls.LARGEUR)
        print(cls.colorier(f"║{texte_centre}║", Couleur.JAUNE))
        print(cls.colorier(f"╚{ligne}╝", Couleur.JAUNE))
        print()

    @classmethod
    def separateur(cls) -> None:
        """Affiche un séparateur."""
        print(cls.colorier("─" * (cls.LARGEUR + 2), Couleur.GRIS))

    @classmethod
    def tour_header(cls, numero_tour: int) -> None:
        """Affiche l'en-tête d'un tour."""
        texte = f"⚔️  TOUR {numero_tour}  ⚔️"
        print()
        print(cls.colorier(cls.gras(texte.center(cls.LARGEUR + 2)), Couleur.CYAN))
        cls.separateur()

    @classmethod
    def attaque(cls, attaquant_nom: str, attaquant_icone: str,
                cible_nom: str, frappe_nom: str, frappe_icone: str) -> None:
        """Affiche une action d'attaque."""
        msg = f"{attaquant_icone} {attaquant_nom} utilise {frappe_icone} {frappe_nom} sur {cible_nom}!"
        print(cls.colorier(msg, Couleur.MAGENTA))

    @classmethod
    def esquive(cls, personnage_nom: str, personnage_icone: str) -> None:
        """Affiche une esquive réussie."""
        msg = f"   💨 {personnage_icone} {personnage_nom} esquive l'attaque!"
        print(cls.colorier(msg, Couleur.VERT))

    @classmethod
    def degats(cls, personnage_nom: str, montant: int) -> None:
        """Affiche les dégâts reçus."""
        msg = f"   💥 {personnage_nom} reçoit {montant} dégâts!"
        print(cls.colorier(msg, Couleur.ROUGE))

    @classmethod
    def statut(cls, personnage_icone: str, personnage_nom: str,
               vie_restante: int, vie_max: int, experience: int) -> None:
        """Affiche le statut d'un personnage."""
        # Barre de vie
        pourcentage = vie_restante / vie_max
        longueur_barre = 20
        rempli = int(pourcentage * longueur_barre)
        vide = longueur_barre - rempli

        if pourcentage > 0.6:
            couleur_vie = Couleur.VERT
        elif pourcentage > 0.3:
            couleur_vie = Couleur.JAUNE
        else:
            couleur_vie = Couleur.ROUGE

        barre = cls.colorier("█" * rempli, couleur_vie) + cls.colorier("░" * vide, Couleur.GRIS)

        print(f"   {personnage_icone} {personnage_nom}: [{barre}] "
              f"{cls.colorier(f'{vie_restante}/{vie_max}', couleur_vie)} ❤️  | "
              f"XP: {cls.colorier(str(experience), Couleur.CYAN)} ✨")

    @classmethod
    def victoire(cls, vainqueur_icone: str, vainqueur_nom: str,
                 vainqueur_titre: str) -> None:
        """Affiche le message de victoire."""
        print()
        ligne = "═" * cls.LARGEUR
        print(cls.colorier(f"╔{ligne}╗", Couleur.JAUNE))

        msg1 = "🏆 VICTOIRE! 🏆".center(cls.LARGEUR)
        print(cls.colorier(f"║{msg1}║", Couleur.JAUNE))

        msg2 = f"{vainqueur_icone} {vainqueur_titre}".center(cls.LARGEUR)
        print(cls.colorier(f"║{msg2}║", Couleur.VERT))

        msg3 = "remporte le combat!".center(cls.LARGEUR)
        print(cls.colorier(f"║{msg3}║", Couleur.VERT))

        print(cls.colorier(f"╚{ligne}╝", Couleur.JAUNE))
        print()

    @classmethod
    def presentation_personnage(cls, icone: str, titre: str,
                                frappes: list) -> None:
        """Affiche la présentation d'un personnage."""
        print(f"  {icone} {cls.gras(titre)}")
        print(cls.colorier("     Attaques:", Couleur.GRIS))
        for frappe in frappes:
            print(f"       {frappe}")
        print()

    @classmethod
    def intro(cls) -> None:
        """Affiche l'introduction du combat."""
        art = """
    ⚔️  ═══════════════════════════════════════════════════  ⚔️

         🏔️   Dans les terres désolées de la Terre du Milieu   🏔️

              Le Bien et le Mal s'affrontent une fois de plus...

    ⚔️  ═══════════════════════════════════════════════════  ⚔️
        """
        print(cls.colorier(art, Couleur.JAUNE))
