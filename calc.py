#suma
def suma(a, b):
    return a + b

#resta
def resta(a, b):
    return a - b

#multiplicacion
def multi(a, b):
    return(a * b)

#division 
def div(a, b):
    if b == 0:
        return "loca que hace dividiendo entre 0 mae esta loco usted"
    else:
        return a / b
    

#ui
print("1: suma")
print("2: resta")
print("3: multiplicacion")
print("4: division")

while True:
    opcion = input("Ingrese una opcion (1-4): ")
    if opcion in ['1', '2', '3', '4']:
        a = float(input("Ingrese el primer numero: "))
        b = float(input("Ingrese el segundo numero: "))

        if opcion == '1':
            print("Resultado:", suma(a, b))
        elif opcion == '2':
            print("Resultado:", resta(a, b))
        elif opcion == '3':
            print("Resultado:", multi(a, b))
        elif opcion == '4':
            print("Resultado:", div(a, b))
    else:
        print("Opcion invalida. Por favor ingrese un numero del 1 al 4.")