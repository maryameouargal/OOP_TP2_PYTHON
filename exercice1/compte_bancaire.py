
class CompteBancaire:
    def __init__(self, titulaire: str, solde_initial: float = 0):
        # attribut protégé 
        self._titulaire = titulaire
        # attribut privé 
        self.__solde = solde_initial
    def deposer(self, montant: float):
        if montant > 0:
            self.__solde += montant
        else:
            print("Erreur!!! : le montant du dépôt doit être positif.")

    def retirer(self, montant: float):
        if 0 < montant <= self.__solde:
            self.__solde -= montant
        else:
            print("Erreur!!! : montant invalide ou solde insuffisant.")

    @property
    def solde(self) -> float:
        # lecture seule : on expose la valeur sans permettre de la modifier
        return self.__solde

    def __str__(self):
        return f"Client : {self._titulaire} | Solde actuel : {self.solde} €"