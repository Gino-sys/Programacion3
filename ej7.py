def step(numero):
    numero = str(numero)
    
    for i in range(len(numero) - 1):
        if abs(int(numero[i]) - int(numero[i+1])) != 1:
            return False
            
    return True


numero = int(input("Ingrese un número: "))

print(step(numero))