import random
empresa=" FARMATODO C.A"
rif=" J-1002515"
codigoF= 1020
fecha= "02/09/2025"
cliente= "Maria Molina"
producto= "compota Osole"
precio= random.randint(7,10)
cantidad=random.randint(7,10)
total=precio*cantidad
compra_exitosa=True

print("-"*30)
print("empresa", empresa)
print("rif", rif)
print("-"*30)
print("factura Nº",codigoF)
print("cliente:",cliente)
print("-"*30)
print("producto:",cantidad, producto,"precio unidad-->",precio)
print("-"*30)
print("TOTAL:", total)