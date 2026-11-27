from client import Client

# 1) Création d'un client 
cli = Client("RINA")

# 2) Opérations sur SON compte
cli.compte.deposer(450)
cli.compte.retirer(70)

# 3) Affichage via la méthode du client
cli.afficher()

# 4) Test des erreurs
print("\n Tests de sécurité ")
cli.compte.deposer(-100)
cli.compte.retirer(9999)

# 5) On vérifie qu'on ne peut pas casser le solde directement
print("\nTentative de piratage ")
try:
    cli.compte.__solde = 999999
    print("Le piratage a réussi (ceci ne devrait pas s'afficher)")
except AttributeError as e:
    print(f"Refusé par Python : {e}")