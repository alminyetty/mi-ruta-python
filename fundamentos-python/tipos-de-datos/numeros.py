
#Tipo de datos numericos.
#Aqui vere los distintos tipos de datos numericos en python y como se utilizan.

#Existen tres tipos de datos:
    #1- (int): Numeros enteros: NO TIENEN PARTE DECIMALES
    #2- (float): Numeros con puntos flotantes: SI TIENEN PARTE DECIMALES
    #3- (numeros complejos)

    #EMPEZAMOS CON NUMEROS ENTEROS


num = 10
num2 = "10"
consepto_espercial = 1_000_000 # Python ofrece esta convencion para declarar numeros grandes para separar decimales sin afectar el tipo de dato.

print(type(num)) # Tipo de dato numerico
print(type(num2)) # Tipo de dato string
print(type(consepto_espercial)) # Tipo de dato entero

# print(num + num2) Sin una conversion o casting, esta salida daria ERROR
print(f' La suma de num + num2 es: {num + int(num2)}') # Esta es la forma correcta para evitar un Error


#En python de declaracion de un numero no tiene limite. Este puede ser tan grande que depende el tamano de la memoria del pc.

#NUMEROS FLOTANTES


num1 = 10.32
print(type(num1)) # Tipo de dato flotante

