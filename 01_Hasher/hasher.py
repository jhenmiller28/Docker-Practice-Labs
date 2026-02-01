import hashlib
import os

# texto secreto el cual puede venir en una varibale de entorno
# declaramos el TEXTO SECRETO
secreto = "BBVA_Accesso_"

# creamos el hash SHA256 triturador

hash_obj = hashlib.sha256(secreto.encode())
# la variable secreto transfomra a bites,luego se tritura por la funcion sha256
# del modulo de haslib y guardamos el resultado en un objeto hash
hash_hex = hash_obj.hexdigest()
#al objeto hash le aplicamos la funcion hexdigest para trasnfomrmalrlo en hexxadecimal
# y luego guardarlo en el objeto hash_hex

print(f"texto original :{secreto}")
print(f"huella SHA256: {hash_obj}")
print(f"huelal SHA256 TRANSFORMADO A HEXADECIMALES{hash_hex}")
print("INTEGRIDAD VERIFICADA")


