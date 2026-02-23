


renglon = 0
maximo_renglon = 10
maximo_columna = 16
cadena_renglon_columna = ''

while renglon < maximo_renglon:
    columna = 0
    while columna < maximo_columna:
        cadena_renglon_columna += '♥' + ' ' # cambie el '=' por un '+=' , porque se estaba sobrescribiendo 
        columna = columna + 1
    cadena_renglon_columna = cadena_renglon_columna + '\n'
    renglon = renglon + 1

print(cadena_renglon_columna)