temp1 = float(input("Donnez une température en °C"))
temp2 = float(input("Donnez une autre température en °C"))
temp3 = float(input("Donnez encore une autre température en °C"))

plusgrande = temp1
if temp2 > plusgrande:
    plusgrande = temp2
elif temp3 >plusgrande :
    plusgrande = temp3

print(f"La température la plus grande est {plusgrande}")
