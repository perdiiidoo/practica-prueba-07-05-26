
horas = int(input("horas: "))
tipo = int(input("tipo (1.auto, 2.moto, 3.camion): "))
base = 2000 * horas
if horas >12:
    print("Maximo 12 horas")
elif tipo == 2:   
    total = base * 0.50
    print("50% descuento aplicado")
elif tipo == 3:
    total = base * 1.30
    print("recargo camion 30% aplicado")
elif tipo == 1 and horas >= 3: 
    total = base * 0.90
    print("descuento auto 10% aplicado")
else: 
    total = base 
    print("precio normal aplicado")
print(f"total: ${total:.0f}")
