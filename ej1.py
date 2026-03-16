def buscar(lista, numero):
    return lista.index(numero)

lista = [4, 7, 12, 19, 25]
print(lista)
buscado = int(input("Ingrese el número a buscar: "))

print("La posición es:", buscar(lista, buscado))