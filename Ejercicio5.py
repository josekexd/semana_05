#5
# Implementa dos funciones: una que ordene la lista original (referencia) y otra que devuelva una copia ordenada.

def ordenar_original(lista):
    lista.sort()

def devolver_copia_ordenada(lista):
    return sorted(lista)

precios = [50, 10, 35, 5]
print("Original antes:", precios)

ordenar_original(precios)
print("Original después:", precios)  
print("-" * 30)

edades = [25, 18, 40, 30]
print("Original antes:", edades)

edades_ordenadas = devolver_copia_ordenada(edades)
print("Nueva copia ordenada:", edades_ordenadas)  
print("Original después:", edades)  