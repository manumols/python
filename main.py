
from datetime import datetime

# COMPROBAR EDAD
def comprobar_edad():
    edad = pedir_numero("\nQue edad tienes?: ", "Por favor introduce una edad válida")
    if edad >= 18:
        print("Puedes pasar\n")
    else:
        print("No Puedes Pasar\n")


# LOGIN + INTENTOS
PASSWORD_DEFAULT = "1234"
PASSWORD_FILE = "password.txt"
HISTORIAL_FILE = "historial.txt"

LOGIN_OK = "correcto"
ERROR_USER = "usuario incorrecto"
ERROR_PASSWORD = "password incorrecta"
ERROR_BOTH = "ambos incorrectos"

PASSWORD_CHANGED = "password cambiada"
PASSWORD_CURRENT_WRONG = "password actual incorrecta"
PASSWORD_EMPTY = "password vacia"
PASSWORD_CONFIRM_ERROR = "confirmacion incorrecta"


def guardar_historial(mensaje):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M")
    with open(HISTORIAL_FILE, "a") as archivo:
        archivo.write(fecha + " - " + mensaje + "\n")


def ver_historial():
    try:
        with open(HISTORIAL_FILE, "r") as archivo:
            historial = archivo.read().strip()

        if historial == "":
            print("El Historial esta Vacio")
        else:
            print("------ HISTORIAL ------")
            print(historial)
            print("-----------------------")
    
    except FileNotFoundError:
        print("No existe historial")


def limpiar_historial():
    with open(HISTORIAL_FILE, "w") as archivo:
        pass


def confirmacion(mensaje, validas, afirmativas):
    respuestas_validas = validas
    respuestas_afirmativas = afirmativas
    respuesta = pedir_datos(mensaje)
    respuesta_limpia = respuesta.strip().lower()

    while respuesta_limpia not in respuestas_validas:
        print("Por favor introduce una respuesta correcta (Y/N)\n")
        respuesta_limpia = pedir_datos(mensaje).strip().lower()
     
    return respuesta_limpia in respuestas_afirmativas

def leer_password():
    try:
        with open(PASSWORD_FILE, "r") as archivo:
            password = archivo.read().strip()

        if password == "":
            guardar_password(PASSWORD_DEFAULT)
            return PASSWORD_DEFAULT

        return password

    except FileNotFoundError:
        guardar_password(PASSWORD_DEFAULT)
        return PASSWORD_DEFAULT


def guardar_password(new_password):
    with open(PASSWORD_FILE, "w") as archivo:
        archivo.write(new_password)


def reset_password():
    global PASSWORD_CORRECTO
    guardar_password(PASSWORD_DEFAULT)
    PASSWORD_CORRECTO = PASSWORD_DEFAULT
    guardar_historial("Password reseteada")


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
            print("\nLogin Correcto")
            guardar_historial("Login correcto")
            main_menu(usuario)
            return

        elif resultado == ERROR_PASSWORD:
            intentos = fun_intentos(intentos, "La contraseña introducida es incorrecta")
            guardar_historial("Intento fallido: contraseña incorrecta")

        elif resultado == ERROR_USER:
            intentos = fun_intentos(intentos, "El usuario introducido es incorrecto")
            guardar_historial("Intento fallido: usuario incorrecto")

        elif resultado == ERROR_BOTH:
            intentos = fun_intentos(intentos, "Los datos son incorrectos")
            guardar_historial("Intento fallido: usuario y contraseña incorrectos")

    if intentos == 0:
        print("Usuario Bloqueado")
        guardar_historial("Usuario bloqueado por superar intentos")


def mostrar_menu():
    print("             VALIDADOR DE ACCESO +18\n")
    print("1. Comprobación de Edad")
    print("2. Mostrar Usuario Actual")
    print("3. Cambiar contraseña")
    print("4. Resetear Password")
    print("5. Mostrar Historial")
    print("6. Borrar Historial")
    print("7. Salir\n")


def cambiar_password():
    global PASSWORD_CORRECTO

    password_actual = pedir_datos("Cual es tu password actual?: ")

    if password_actual != PASSWORD_CORRECTO:
        return PASSWORD_CURRENT_WRONG

    print("\nVamos a proceder a cambiar tu password\n")

    nuevo_password = pedir_datos("Nuevo password: ")

    if nuevo_password == "":
        return PASSWORD_EMPTY

    confirm_password = pedir_datos("Confirma tu nuevo password: ")

    if nuevo_password != confirm_password:
        return PASSWORD_CONFIRM_ERROR

    guardar_password(nuevo_password)
    PASSWORD_CORRECTO = nuevo_password
    return PASSWORD_CHANGED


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
        resultado_password = cambiar_password()

        if resultado_password == PASSWORD_CHANGED:
            print("El Password se ha cambiado correctamente\n")
            guardar_historial("Password cambiada correctamente")

        elif resultado_password == PASSWORD_CURRENT_WRONG:
            print("\nEl password introducido no coincide con el actual")
            print("Volviendo al menú...\n")
            guardar_historial("Cambio de password fallido: password actual incorrecta")

        elif resultado_password == PASSWORD_EMPTY:
            print("\nLa contraseña no puede estar vacía")
            print("Volviendo al menú...\n")
            guardar_historial("Cambio de password fallido: password vacía")

        elif resultado_password == PASSWORD_CONFIRM_ERROR:
            print("\nLos datos introducidos no coinciden")
            print("Volviendo al menú...\n")
            guardar_historial("Cambio de password fallido: confirmación incorrecta")

        return True

    elif eleccion == 4:
        if confirmacion("Seguro que quieres resetear el password? (Y/N): ", ["y", "n", "yes", "no"], ["y", "yes"]):
            reset_password()
            print("El password se ha reseteado\n")

        else:
            print("Operacion Cancelada")

        print("volviendo al menu...\n")  
        return True
    
    elif eleccion == 5:
        print("\nMostrando Historial\n")
        ver_historial()
        print("volviendo al menu...\n")
        return True

    elif eleccion == 6:
        if confirmacion("¿Seguro que quieres borrar el historial? (Y/N): ", ["y", "n", "yes", "no"], ["y", "yes"]):
            limpiar_historial()
            print("Historial borrado correctamente\n")
        
        else:
            print("Operacion Cancelada\n")

        print("Volviendo al menu...\n")       
        return True

    elif eleccion == 7:
        print("Saliendo del programa")
        guardar_historial("Usuario salió del programa")
        return False

    else:
        print("\nOpcion no valida\n")
        return True


def main_menu(usuario):
    programa_activo = True

    print(f"\nBienvenido {usuario}\n")

    while programa_activo:
        mostrar_menu()
        eleccion = pedir_numero("Elige una opcion: ", "Opcion no valida")
        programa_activo = procesar_eleccion(eleccion, usuario)


iniciar_login()