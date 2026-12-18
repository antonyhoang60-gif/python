#%%
for i in range(10, -1, -1):
    print(i)
print("Démmarage de la station")
# %%
n = int(input("Donnez un nombre entier"))
for i in range(1,11):
    print(n,"x", i, "=", n * i)
# %%
n = int(input("Donnez un nombre entier"))
somme = 0
for i in range (1, n + 1):
    somme += i
print(somme)

# %%
humidite = int(input("Donnez un pourcentage d'humidité"))
while not 0 <= humidite <= 100:
    print("Valeur interdite")
    humidite = int(input("Donnez un pourcentage d'humidité"))
# %%
import random
nombre = random.randint(1, 50)
compteur = 0
while essai != nombre :
    if essai > nombre:
        print("Plus bas")
        compteur += 1
        essai = int(input("Donnez un nombre"))
    else : 
        print("Plus haut")
        compteur += 1
        essai = int(input("Donnez un nombre"))
print(f"Tu as réussi au bout de {compteur} essais")
# %%

temperature = float(input("Donnez une température en °C"))
moyenne = temperature
maxi = temperature
mini = temperature
for i in range (4):
    temperature = float(input("Donnez une température en °C"))
    moyenne += temperature
    if temperature > maxi:
        maxi = temperature
    if temperature < mini:
        mini = temperature
moyenne = moyenne/5

print(f"La moyenne est de {moyenne} °C,la plus petite température est : {mini}°C et la plus grande température est : {maxi}°C ")
# %%
nombre = int(input("Donnez un nombre entier"))
for i in range (1, nombre + 1):
   if  (nombre % i )  == 0:
        print(i)
# %%
