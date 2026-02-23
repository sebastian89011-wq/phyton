
numero_inicial = int(input("Ingresar numero inicial: "))

numero_final = int(input("Ingresar numero final: "))

if numero_inicial == numero_final:
    print(numero_inicial,end=".")

if numero_inicial <= numero_final:
    while numero_inicial <= numero_final:
        if numero_inicial < numero_final :
            print(numero_inicial,end=", " )
        else:
            print('y',numero_inicial,end=".")
        
        numero_inicial+=1

