precio = float(input("precio:  "))
socio = input("¿socio? s/n: ")

if precio > 50000 and socio == "s":
    descuento = 0.20
elif precio > 50000 and socio == "n":
    descuento = 0.10
elif precio <= 50000 and socio == "s":
    descuento = 0.05
else:
    descuento = 0

final = precio * (1-descuento)
print(f"final: ${final:.2f}")

