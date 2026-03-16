def palindromo(palabra):
    if palabra == palabra[::-1]:
        print("Es palíndromo")
    else:
        print("No es palíndromo")
        
palabra = input("Ingrese una palabra: ")

palindromo(palabra)