total_cuenta = int(input("ingrese total de cuenta "))
if total_cuenta <= 50:
    porcentaje_propina = 0.15
else:
    porcentaje_propina = 0.10
propina = total_cuenta * porcentaje_propina
total_final = total_cuenta + propina
print(f"la propina es: {propina}")
print(f"el total final es: {total_final}")