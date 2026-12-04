Horario = int(input("ingrese la cantidad de horas: "))
if Horario >= 5 :
 total = 10 # NO SIRVE
 print("si llegas despues de la 5 horas te cobran 10 el estacionamiento")
else:
    total = Horario * 2 
    print(f"para {Horario} total en pagar el estacionamiento es :{total}")
    #no se lo que pasa 
