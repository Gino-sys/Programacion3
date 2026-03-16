def buscar(lista, numero):
    return lista.index(numero)

vector = [4, 7, 12, 19, 25]

buscado = int(input("Ingrese el número a buscar: "))

print("La posición es:", buscar(vector, buscado))