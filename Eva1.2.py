vlan = int(input("Introduzca número de VLAN: "))
if vlan >= 1 and vlan <= 1005:
    print("La VLAN corresponde al rango NORMAL.")
elif vlan >= 1006 and vlan <= 4094:
    print("La VLAN corresponde al rango EXTENDIDO.")
else:
    print("Numero de VLAN está fuera de rango")
