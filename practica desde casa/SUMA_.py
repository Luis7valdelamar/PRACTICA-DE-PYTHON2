usuario = input("Ingrese su nombre: ")
numero_uno = float(input(usuario + ", ingrese el primer número: "))
numero_dos = float(input(usuario + ", ingrese el segundo número: "))
if numero_uno >= 0 and numero_dos >= 0:
    print(usuario + ", el numero ingresado es ", numero_uno, " y ", numero_dos, " respectivamente.")
    resultado = numero_uno + numero_dos
    print(usuario + ", el resultado de la suma es: ", round(resultado, 2))
else:
    print(usuario + ", el número ingresado es negativo, por favor ingrese un número positivo.")