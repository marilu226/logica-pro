print("tienes medio de transporte?")
respuesta=input()

if respuesta.lower()=="si":
    print("Puedes ir a la fiesta")
if respuesta.upper()=="NO":
    print("No puedes ir a la fiesta")

print("Dime tu notas de los 3 lapsos")
n1=float(input("lapso 1->"))
n2=float(input("lapso 2->"))
n3=float(input("lapso 3->"))
promedio=(n1+n2+n3)/3
print(f"Tu promedio es {round(promedio,2)}")
if promedio >=10:
    print("APROBADO")
if promedio <10:
    print("REPROBADO")
if promedio>=16:
    print("Buen trabajo, felicitaciones!")
if promedio<7:
    print("esfuerzate mas!")
