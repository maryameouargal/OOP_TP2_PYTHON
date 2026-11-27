from compte_bancaire import CompteBancaire

print(" Ouverture du compte ")
mon_compte = CompteBancaire("Siamois", 500.0)

# 1) Opérations normales
mon_compte.deposer(300)
mon_compte.retirer(100)
print(mon_compte)  

# 2) Lecture du solde via la propriété
print(f"Lecture du solde : {mon_compte.solde} moneyy")

# 3) Test des erreurs 
mon_compte.deposer(-50)
mon_compte.retirer(10000)

# 4) Tentative de modification directe du solde
print("\n Tentative de piratage")
try:
    mon_compte.solde = 99999
except AttributeError as e:
    print(f"Refusé par Py: {e}")