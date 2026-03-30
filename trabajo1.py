clave_correcta = "Python123" #guarda la contraseña valida.
intentos = 0        # inicia el contador.
acceso = False # supone inicialmente que el usuario no ha ingresado.

# repite mientras haya menos de 3 intentos fallidos.
while intentos < 3:
    # solicite contraseña.
    clave_ingreseda = input("Ingrese la contraseña: ")
    # compara si coincide la entrada con la clave valida:
    if clave_ingreseda == clave_correcta:
        print("Accceso permitido") # mostar acceso permitido
        acceso = True 
        break
    else:
        intentos += 1
        print("contraseña incorrecta. Intento", intentos, "de 3")
if acceso   == False: # si al finalizar el bucle el acceso sigue en falso.
    # informar acceso denegado
    print("Accseso denegado. Ha superado el número maximo de intentos")


