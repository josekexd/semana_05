def agregar_producto(inventario, nombre, cantidad):
    
    if nombre in inventario:
        print("El producto ya existe")
    else:
        inventario[nombre] = cantidad
        print(f"Producto '{nombre}' agregado con {cantidad} unidades.")


def actualizar_producto(inventario, nombre, cantidad):
    
    if nombre in inventario:
        inventario[nombre] = cantidad
        print(f"Producto '{nombre}' actualizado a {cantidad} unidades.")
    else:
        print("El producto no existe")


def listar_inventario(inventario):
   
    if not inventario:
        print("El inventario está vacío.")
    else:
        print("Inventario:")
        for producto, cantidad in inventario.items():
            print(f" {producto}: {cantidad}")