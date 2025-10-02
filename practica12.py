
salariob=200
print("Bienvenido trabajador")
print("Indique su nombre?")
nombre=input()
print("Indique su monto de ventas")
montov=float(input())
print("Indique la cantidad de horas extras trabajadas")
horasex=int(input())
comision=montov*0.30
canth=horasex*5
deducciones=salariob*0.05
salariot=comision+canth+salariob-deducciones
print(f"""el salario del trabajor {nombre} es de {salariot}""")
print("buenas noches")
