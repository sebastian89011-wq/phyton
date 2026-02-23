import math 


longitud = int(input("Ingrese un numero impar para establecer la longitud horizontal mas larga del rombo: "))

caracter = input("Ingrese el caracter que tendra el rombo: ")
cont = 0
cont2 = 0
cont3 = 0
mitad = int(longitud / 2) 

while cont < longitud:

    print(" " * abs(mitad - cont) , end="")

    while(cont3 <= cont2):

        print(caracter,end="")
        cont3+=1
        
        
    print("")
    cont3 = 0
    if cont >= mitad:
        cont2-=2
    else:
        cont2+=2
    
    cont+=1