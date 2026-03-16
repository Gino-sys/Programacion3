anio = int(input("ingrese el anio que desea ingresar: "))

def biciesto(anio):
    if anio % 4 == 0:
        print("el anio es biciesto")
    elif anio % 100 != 0:
        print("el anio no es biciesto")
    elif anio % 400 == 0:
        print("el anio es biciesto")
        
biciesto(anio)