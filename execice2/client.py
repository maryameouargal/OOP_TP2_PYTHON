from compte_bancaire import CompteBancaire


class Client:
    def __init__(self, nom: str):
        self.nom = nom
        # COMPOSITION : le client "possède" son propre compte
        self.compte = CompteBancaire()

    def afficher(self):
        print(f"Client : {self.nom} | Solde : {self.compte.get_solde()}€")