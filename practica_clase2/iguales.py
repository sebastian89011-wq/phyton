
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
num3 = float(input("Ingrese el tercer número: "))


if num1 == num2:
    if num1 == num3:
        print("Los valores",num1,num2,"y",num3,"son iguales")
    else:
        print("Los valores",num1,num2,"y",num3,"no son iguales")
else:
    print("Los valores",num1,num2,"y",num3,"no son iguales")