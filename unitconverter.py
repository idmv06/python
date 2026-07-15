#ui
print("asdasdasd:")


while True:
    print("1: celcius a farenheit")
    print("2: celcius a kelvin")
    print("3: farenheit a celcius")
    print("4: farenheit a kelvin")
    print("5: kelvin a celcius")
    print("6: kelvin a farenheit")
    option = input("Seleccione una opcion: ")
    
    if option == "1": 
        a = float(input("Ingrese la temp en celcius: "))
        farenheit = (a * 9/5) + 32
        print(f"{a}° en celcius es igual a {farenheit} en farenheit")
        
    elif option == "2":
        a = float(input("Ingrese la temp en celcius: "))
        kelvin = a + 273.15
        print(f"{a}° en celcius es {kelvin} en kelvin")
        
    elif option == "3":
        a = float(input("Ingrese la temp en farenheit: "))
        celcius = (a - 32) * 5/9
        print(f"{a}° en farenheit es {celcius} en celcius")
        
    elif option == "4":
        a = float(input("Ingrese la temp en farenheit: "))
        kelvin = ((a - 32) * 5/9) + 273.15
        print(f"{a}° en farenheit es {kelvin} en kelvin")
        
    elif option == "5":
        a = float(input("Ingrese la temp en kelvin: "))
        celcius = a - 273.15
        print(f"{a}° en kelvin es {celcius} en celcius")
        
    elif option == "6":
        a = float(input("Ingrese la temp en kelvin: "))
        farenheit = ((a - 273.15) * 9/5) + 32
        print(f"{a}° en kelvin es {farenheit} en farenheit")
        
    else:
        print("mae di ponga algo que si sirva no? manda huevo")