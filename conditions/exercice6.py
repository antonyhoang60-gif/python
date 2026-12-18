annee = int(input("Donnez une année : "))

if (annee % 4 == 0 and not annee % 100 == 0) or annee % 400 == 0:
    print("C'est une année bissextile")
else:
    print("Ce n'est pas une année bissextile")
