# COMPROBAR EDAD
def comprobar_edad():
    edad = pedir_numero("\nQue edad tienes?: ", "Por favor introduce una edad válida" )
    if edad >= 18:
        print("Puedes pasar\n")
    else:
        print("No Puedes Pasar\n")

# LOGIN + INTENTOS

LOGIN_OK = "correcto"
ERROR_USER = "usuario incorrecto"
ERROR_PASSWORD = "password incorrecta"
ERROR_BOTH = "ambos incorrectos"

def leer_password():
    archivo = open("password.txt", "r")
    password = archivo.read().strip()
    archivo.close()
    return password

def guardar_password(new_password):
    archivo = open("password.txt", "w")
    archivo.write(new_password)
    archivo.close()

USUARIO_CORRECTO = "admin"
PASSWORD_CORRECTO = leer_password()


def pedir_numero(pregunta, mensaje_error):
    variable = input(pregunta)
    while not variable.isdigit():
        print(f"\n{mensaje_error}\n")
        variable = input(pregunta)
    variable = int(variable)
    return variable

def pedir_datos(mensaje):
    datos = input(mensaje)
    return datos

def login(usuario, password):
    usuario_ok = usuario.lower() == USUARIO_CORRECTO
    password_ok = password == PASSWORD_CORRECTO

    if usuario_ok and password_ok:
        return LOGIN_OK

    if not usuario_ok and not password_ok:
        return ERROR_BOTH

    if not usuario_ok:
        return ERROR_USER

    return ERROR_PASSWORD

def fun_intentos(intentos, mensaje_1):
    intentos -= 1
    print(mensaje_1)
    print(f"Te quedan {intentos} intentos.")
    return intentos

def iniciar_login():
    intentos = 3

    while intentos > 0:
        usuario = pedir_datos("Usuario: ")
        password = pedir_datos("Password: ")
        resultado = login(usuario, password)

        if resultado == LOGIN_OK:
            print("Login Correcto")
            main_menu(usuario)
            return
        elif resultado == ERROR_PASSWORD:
            intentos = fun_intentos(intentos, "La contraseña introducida es incorrecta")
        elif resultado == ERROR_USER:
            intentos = fun_intentos(intentos, "El usuario introducido es incorrecto")
        elif resultado == ERROR_BOTH:
            intentos = fun_intentos(intentos, "Los datos son incorrectos")
    if intentos == 0:
        print("Usuario Bloqueado")

def mostrar_menu():
    print("             VALIDADOR DE ACCESO +18\n")
    print("1. Comprobación de Edad")
    print("2. Mostrar Usuario Actual")
    print("3. Cambiar contraseña")
    print("4. Salir\n")

def cambiar_password():
    global PASSWORD_CORRECTO
    password_actual = pedir_datos( "Cual es tu password actual?: ")

    if password_actual != PASSWORD_CORRECTO:
        print("\nEl password introducido no coincide con el actual")
        print("volviendo al menu...\n")
        return
    else:
        print("\nVamos a proceder a cambiar tu password\n")
        nuevo_password = pedir_datos("Nuevo password: ")
        if nuevo_password == "":
            print("\nLa contraseña no puede estar vacía\n Volviendo al menú...\n")
            return
    
        confirm_password = pedir_datos("Confirma tu nuevo password: ")

        if nuevo_password == confirm_password:
            guardar_password(nuevo_password)
            PASSWORD_CORRECTO = nuevo_password
            print("El Password se ha cambiado correctamente\n")
        else:
            print("Los datos introducidos no coinciden\n Volviendo al menu...\n")

def procesar_eleccion(eleccion, usuario):
    if eleccion == 1:
        print("Has elegido Comprobar tu edad")
        comprobar_edad()
        print("volviendo al menu...\n")
        return True
    elif eleccion == 2:
        print(f"\nEl usuario actual es {usuario}\n")
        print("volviendo al menu...\n")
        return True
    elif eleccion == 3:
        print("Has elegido cambiar contraseña")
        cambiar_password()
        return True
    elif eleccion == 4:
        print("Saliendo del programa")
        return False
    else:
        print("\nOpcion no valida\n")
        return True

def main_menu(usuario):
    programa_activo = True
    #Informacion del menu y opciones
    print(f"Bienvenido {usuario}\n")

    while programa_activo:
        mostrar_menu()
        eleccion = pedir_numero("Elige una opcion: ", "Opcion no valida")
        programa_activo = procesar_eleccion(eleccion, usuario)
        
        
iniciar_login()