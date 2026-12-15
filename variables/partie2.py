temperature = float(input("Donnez une température en °C"))
f = temperature * 9/(5+32)
print(f)

t1 = float(input("Donnez une température en °C"))
t2 = float(input("Donnez une autre température en °C"))
t3 = float(input("Donnez encore une température en °C"))
moyenne = (t1+t2+t3)/3
print(f"{moyenne:.1f}")

temps = int(input("Donnez une durée en secondes"))
heures = temps // 3600
reste = temps % 3600
minutes = reste // 60
secondes = reste % 60

print(f"{temps} donne {heures} h, {minutes}, min et {secondes},s")