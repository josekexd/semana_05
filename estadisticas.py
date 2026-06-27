def promedio(numeros):
    if len(numeros) == 0:
        return 0
    return sum(numeros) / len(numeros)


def maximo(numeros):
    if len(numeros) == 0:
        return None
    return max(numeros)


def minimo(numeros):
    if len(numeros) == 0:
        return None
    return min(numeros)