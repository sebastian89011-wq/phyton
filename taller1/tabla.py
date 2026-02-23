

numero = 0
cuadrado = 0
cubo = 0

print("numero",'\t',"cuadrado",' ',"cubo")
while numero <= 5:
    print(f"{numero:>5}\t{cuadrado:>8}{cubo:>8}")
    numero+=1
    cuadrado = numero ** 2 
    cubo = numero ** 3
