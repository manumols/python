# COMPROBAR EDAD
def comprobar_edad():
    edad =int(input("Que edad tienes?: "))

    if edad >= 18:
        print("Puedes pasar")
    else:
        print("No Puedes Pasar")


# LOGIN + INTENTOS

LOGIN_OK = "correcto"
ERROR_USER = "usuario incorrecto"
ERROR_PASSWORD = "password incorrecta"
ERROR_BOTH = "ambos incorrectos"



USUARIO_CORRECTO = "admin"
PASSWORD_CORRECTO = "1234"


def pedir_datos():
    usuario = input("Usuario: ")
    password = input("Password: ")
    return usuario, password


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


def iniciar_login():
    intentos = 3

    while intentos > 0:
        usuario, password = pedir_datos()
        resultado = login(usuario, password)

        if resultado == LOGIN_OK:
            print("Login Correcto")
            main_menu(usuario)
            return
        elif resultado == ERROR_PASSWORD:
            intentos -= 1
            print("La contraseña introducida es incorrecta")
            print(f"Te quedan {intentos} intentos.")
        elif resultado == ERROR_USER:
            intentos -= 1
            print("El usuario introducido es incorrecto")
            print(f"Te quedan {intentos} intentos.")
        elif resultado == ERROR_BOTH:
            intentos -= 1
            print("Los datos introducidos son incorrectos")
            print(f"Te quedan {intentos} intentos.")

    if intentos == 0:
        print("Usuario Bloqueado")


def main_menu(usuario):
    eleccion_valida = False
    #Informacion del menu y opciones
    print(f"Bienvenido {usuario}\n")
    

    

    while eleccion_valida == False:
        print("TITULO DEL MENU")
        print("1. Comprobación de Edad")
        print("2. Opción 2")
        eleccion = input("Elige una opcion: ")
        if eleccion == "1":
            print("Has elegido Comprobar tu edad")
            eleccion_valida = True
            comprobar_edad()
        elif eleccion == "2":
            print("Saliendo del programa")
            eleccion_valida = True
        else:
            print("Opcion no valida\n")
            eleccion_valida = False
        


iniciar_login()