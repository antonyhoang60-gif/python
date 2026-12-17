batterie = int(input("Entrer le niveau de batterie : "))
if not 0 <= batterie <= 100:
    print("Valeur invalide")

if batterie <=100 and batterie >= 80 :
    print("Pleine")
elif batterie < 80 and batterie >=30:
    print("Moyenne")
elif batterie < 30 and batterie >= 10 :
    print("Faible")
elif batterie < 10 and batterie >=0 :
    print("Critique")

