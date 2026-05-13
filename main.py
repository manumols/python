#COMPROBAR EDAD
def comprobar_edad(edad):
    if edad >= 18:
        print("Puedes pasar")
    else:
        print("No Puedes Pasar")

#LOGIN + intentos

def login(usuario, password):
    if usuario.lower() == "admin" and password == "1234":
        return True
    else:
        return False


def iniciar_login():
    intentos = 3

    while intentos > 0:
        usuario = input("Usuario: ")
        password = input("Password: ")

        if login(usuario, password):
            print("Login Correcto")
            break
        else:
            intentos -= 1
            print("Datos incorrectos")
            print(f"Te quedan {intentos} intentos.")
    if intentos == 0:
        print("Usuario Bloqueado")
    
                  


iniciar_login()