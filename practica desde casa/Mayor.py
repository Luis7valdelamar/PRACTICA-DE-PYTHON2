print("********************************************************************")
print("Programa para detrminar ¿Cuál es el número mayor entre tres números?")
print("********************************************************************")
usuario = input("Ingrese su nombre: ")
numero_uno = int(input(usuario + ", ingrese el primer número: "))
numero_dos = int(input(usuario + ", ingrese el segundo número: "))
numero_tres = int(input(usuario + ", ingrese el tercer número: "))
if numero_uno > numero_dos and numero_uno > numero_tres:
    print(usuario + ", el número mayor es: ", numero_uno, " de los tres números ingresados.")
else:
    if numero_dos > numero_tres:
        print(usuario + ", el número mayor es: ", numero_dos, ", de los tres números ingresados.")
    else:
        print(usuario + ", el número mayor es: ", numero_tres, ", de los tres números ingresados.")
   