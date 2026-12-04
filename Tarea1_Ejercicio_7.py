num = int(input("ingrese el numero: "))
if num % 2 == 0 :
    num_final = num // 2
    print(f"si el numero  {num} es par se le saca la mitad a :{num_final}")
else:
    num_final = num * 2
    print(f"si el numero {num} es impar se multiplica el doble: {num_final}")
