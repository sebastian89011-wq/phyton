bandera = 0

nombre = input("Ingrese su nombre completo: ")
caracter = input("Teclee un solo caracter que sera su marco alrededor del nombre: ")

cantidad = 0

while cantidad < len(nombre) + 2:
    print(caracter,end="")
    cantidad+=1


cantidad = 0
print("")
print(f"*{nombre}*")

while cantidad < len(nombre) + 2:
    print(caracter,end="")
    cantidad+=1


    




