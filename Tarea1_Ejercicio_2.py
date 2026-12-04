Celsius = int(input("Ingrese la temperatura en grados Celsius: "))
Fahrenheit = (Celsius * 9/5) + 32
print(f"La temperatura en grados Fahrenheit es: {Fahrenheit}")
if Fahrenheit < 50:
    print("hace frio")
elif Fahrenheit > 50 and Fahrenheit < 80:
    print("temblado")
else:
    print("hace calor")
    