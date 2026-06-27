#3
# Crea una funcion agregar(lista, elemento) que añada el elemento al final de la lista. ¿Cambia fuera?
def agregar(lista, elemento):
    lista.append(elemento)

mi_lista = [1, 2, 3]
agregar(mi_lista, 4)
print(mi_lista)  # Resultado: [1, 2, 3, 4]