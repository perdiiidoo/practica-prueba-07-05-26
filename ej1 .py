edad = int(input("ingrese su edad: "))

if edad < 12:
    print("niño: pasa gratis")
elif edad <= 17:
    print("adolescente: media tarifa")
elif edad <= 64:
    print("adulto: tarifa completa")
else:
    print("adulto mayor: media tarifa")  