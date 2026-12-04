print("====================================================")
print("Programa  que determina si un número es par o impar")
print("====================================================")
usuario = input("\n ingrese su nombre:")
numero = int(input(usuario + ", ingrese un número en entero: "))
if numero % 2 == 0:
    print(usuario + ", el número " , numero , " es par.")
elif numero % 2 == 1:
    print(usuario + ", el número " , numero , " es impar.")