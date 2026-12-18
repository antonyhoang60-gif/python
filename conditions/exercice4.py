batterie = int(input("Entrer le niveau de batterie : "))
if not (0 <= batterie <= 100):
    print("Valeur invalide")
elif batterie >= 80:
    print("Pleine")
elif batterie >= 30:
    print("Moyenne")
elif batterie >= 10:
    print("Faible")
else:
    print("Critique")

