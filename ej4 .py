meses = int(input("meses contratados: "))
plan = int(input("plan (1.basico/2.estandar/3.premium): "))
base = 30000 
insc = 10000

if meses>=6 and (plan==1) or (plan==2):
    desc = 0.15
elif meses >= 6 and plan ==3:
    desc = 0.25
elif  3<=meses<=5:
    desc = 0.08
else: 
    desc = 0
mensual = base*(1-desc)
if meses>=6 and (plan==2 or plan==3):
    insc_final = 0
elif plan==2 or plan==3:
    insc_final = insc*0.50
else: insc_final = insc

total_primero = mensual + insc_final
print(f"Mensualidad con descuento: ${mensual:.0f}")
print(f"Costo de inscripción: ${insc_final:.0f}")