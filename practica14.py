print("Bienvenidos a la tienda JUMP-ADIDAS")
print("Como se llama?")
nombre=input()
modelo=input("cual modelo deseas?-->")
talla=int(input("Que talla eres?-->"))
precio=100
descuento=precio*0.25
total=precio-descuento
print(f"""
      Cliente: {nombre}
      Modelo: {modelo}
      talla: {talla}
      descuento: {descuento}
      total a pagar: {total}""")
