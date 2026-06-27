import estadisticas

numeros = [10, 5, 8, 20, 3]

print("Lista:", numeros)
print("Promedio:", estadisticas.promedio(numeros))
print("Máximo:", estadisticas.maximo(numeros))
print("Mínimo:", estadisticas.minimo(numeros))

print("-------------------------------------------------------------")

import inventario

mi_inventario = {}


inventario.agregar_producto(mi_inventario, "Arroz", 10)
inventario.agregar_producto(mi_inventario, "Azúcar", 5)

inventario.actualizar_producto(mi_inventario, "Arroz", 20)

inventario.listar_inventario(mi_inventario)