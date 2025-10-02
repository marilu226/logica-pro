import random
print("Compra de divisas")
cantidad=random.randint(10,100)
tasa_bcv=148.25
tasa_binance=220.10
total_bcv=cantidad*tasa_bcv
total_binance=cantidad*tasa_binance
diferencia=total_binance-total_bcv
print("para comprar", cantidad, "dolares")
print("si es a tasa bcv debes cancelar",total_bcv)
print("si es a tasa binance debes cancelar",total_binance)
print("-"*30)
print("la diferencia a pagar entre ambas es de",round(diferencia,2))