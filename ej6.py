def vocal(frase):
    vocales = "aeiouAEIOU"
    contador = 0
    for i in frase:
        if i in vocales:
            contador += 1
    return contador

frase = str(input("ingrese una frase: "))

res = vocal(frase)

print("la cantidad de vocales es: ", res)