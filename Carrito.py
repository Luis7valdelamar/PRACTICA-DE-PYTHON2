
print("================================")
print("     CARRITO DE COMPRAS     ")
print("================================")

Usuario = input("Ingrese su nombre: ")
print(f"Bienvenido, {Usuario} al carrito de compras")
lista_productos = ["Leche", "Pan", "Huevos", "Queso", "Frutas", "Verduras"]
print(f"{Usuario}, estos son los productos que tienes en el carrito: {lista_productos}")
print("Opciones:")
print("1. Agregar producto")
print("2. Eliminar producto")
opciones = int(input(f" {Usuario} , seleccione una opción: "))
if opciones == 1:
    producto = input("Ingrese el nombre del producto que desea agregar: ").strip().lower()
    lista_productos.append(producto)
    print(f"{Usuario}, el producto {producto} ha sido agregado al carrito.")
    print(f"Productos en el carrito: {lista_productos}")
if opciones == 2:
    producto = input("Ingrese el nombre del producto que desea eliminar: ").strip().lower()
    if producto in lista_productos:
        lista_productos.remove(producto)
        print(f"{Usuario}, el producto {producto} ha sido eliminado del carrito.")
    else:
        print(f"{Usuario}, el producto {producto} no se encuentra en el carrito.")
    print(f"Productos en el carrito: {lista_productos}")
    8