def hanoi(n, origen, destino, auxiliar):
    if n == 1:
        print(origen, "->", destino)
    else:
        hanoi(n-1, origen, auxiliar, destino)
        print(origen, "->", destino)
        hanoi(n-1, auxiliar, destino, origen)

hanoi(3, "A", "C", "B")