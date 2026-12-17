temperature = float(input("Donnez une température en degré Celcius : "))

if temperature < 0:
    print("Gel")
elif temperature > 0 and temperature <= 25:
    print("Normal")
elif temperature > 25 and temperature <= 35:
    print("Chaud")
elif temperature > 35:
    print("Canicule")
