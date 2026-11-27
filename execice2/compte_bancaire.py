class CompteBancaire:
    def __init__(self, solde_initial: float = 0.0):
        # attribut privé : impossible de le modifier de l'extérieur
        self.__solde = solde_initial

    def deposer(self, montant: float):
        if montant > 0:
            self.__solde += montant
            print(f"Dépôt de {montant}€ accepté.")
        else:
            print("Refusé car  le dépôt doit être supérieur à zéro.")

    def retirer(self, montant: float):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
            print(f"Retrait de {montant}€ accepté.")
        else:
            print("Refusé car le montant invalide ou solde insuffisant.")

    def get_solde(self) -> float:
        # on expose la valeur, mais en lecture seule
        return self.__solde