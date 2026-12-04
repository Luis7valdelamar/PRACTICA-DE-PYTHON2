cantidad = int(input("Ingrese la cantidad de camisa: "))
if cantidad <= 0 :
    print("Cantidad no validad. debe ser mayor a cero")
else:
    precio_unitario = 15
    subtotal = cantidad * precio_unitario
if cantidad <= 10 :
    porcentaje = 0
elif cantidad <= 50 :
    porcentaje = 10 
elif cantidad <= 100 :
    porcentaje = 15
else:
    porcentaje = 20
descuento = subtotal * (porcentaje / 100)
total = subtotal - descuento
print(f"Subtotal : {subtotal}")
print(f"Descuento {porcentaje} : {descuento}")
print(f"Total : {total}")
