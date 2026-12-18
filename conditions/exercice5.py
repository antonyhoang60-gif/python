temperature = float(input("Donnez la tempéature en degré Celcius : "))
humidite = int(input("Donnez l'humidité en % : "))

temp_ok = 19 <= temperature <= 24
humi_ok = 40 <= humidite <= 60 

if temp_ok and humi_ok:
    print("La salle est confortable")
elif not temp_ok and not humi_ok:
    print("Le problème est la température et l'humidité")
elif not temp_ok:
    print("Le problème est la température")
else:
    print("Le problème est l'humidité")