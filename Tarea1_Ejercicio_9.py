Lado_a = int(input("Ingresa el numero del lado_a: "))
Lado_b = int(input("Ingrese el numero del lado_b: "))
Lado_c = int(input("Ingrese el numero del lado_c: "))
if(Lado_a + Lado_b > Lado_c) and (Lado_a + Lado_c > Lado_b) and (Lado_b + Lado_c > Lado_a):
    print("Triangulo valido")
else:
    print("Triangulo no valido")