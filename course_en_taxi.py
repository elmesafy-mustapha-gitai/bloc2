prix=float(input("Prix au compteur :"))
heure=int(input("Heure :"))
if heure<0 or heure >23 :
    print("ERREUR")
elif heure >=20 or heure<6 :
    prix=prix*1.5
    print(f"A payer:{prix:.2f} DH")
else :
     print(f"A payer:{prix:.2f} DH")