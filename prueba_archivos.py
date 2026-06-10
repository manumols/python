def leer_password():

    archivo = open("password.txt", "r")
    password = archivo.read().strip()
    archivo.close()
    return password

def guardar_password(nueva_password):
    archivo =open("password.txt", "w")
    archivo.write(nueva_password)
    archivo.close()

nueva_password = input("Indica la nueva contraseña: ")
guardar_password(nueva_password)

password_guardada = leer_password()

print(f"La password guardada es: {password_guardada}")

