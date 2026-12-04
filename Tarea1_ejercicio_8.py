Edad = int(input("Ingrese la edad: "))
if Edad < 0 :
    print("Error: la edad no puede ser negativa")
elif Edad < 13 :
    print("Es un niño")
elif Edad < 18 :
    print("Es un adolecente")
elif Edad < 64 :
    print(" Es un adulto")
else :
    print(" Es un adulto mayor")