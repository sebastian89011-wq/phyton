
numero_inicial = int(input("Ingresar numero inicial: "))

numero_final = int(input("Ingresar numero final: "))

if numero_inicial == numero_final:
    print(numero_inicial,end=".")

if numero_inicial <= numero_final:
    while numero_final >= numero_inicial:
        if numero_inicial < numero_final :
            print(numero_final,end=", " )
        else:
            print('y',numero_final,end=".")
        
        numero_final-=1

