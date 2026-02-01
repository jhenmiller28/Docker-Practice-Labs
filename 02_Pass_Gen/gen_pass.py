import secrets
import string

# definimos la funcion de generar contraseñas
def crear_password(longitud = 20):
    # donde aplicaremos que sean letras + numeros +simbolos

    alfabeto =string.asccii.letters + string.digits + "!#$%&/"
    password = ''.join(secrets.choice(alfabeto)for i in range (longitud))
    return password

print("generador de claves seguras (DevSecOps)")
print(f"nueva clave maestra creada con el generador de contraseñas: {crear_password}")
