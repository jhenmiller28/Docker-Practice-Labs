import hashlib
import os # la libreria necesaria para leer el entorno

# antes mal : texto = "secretoBBVA2026"
# ahora bien : buscamos una variable llamada SECRET_KEY
# SINO LO ENCUENTRA USAR DEFAULT 123 OPR DEFECTO

texto = os.getenv("SECRET_KEY","Default123")
 
# aplicamos la trituradora 
hash_obj = hashlib.sha256(texto.encode())
resultado = hash_obj.hexdigest()

print(f"texto recibido:{texto}")
print(f"texto convertido con hash SHA-256:{resultado}")

"""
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
"""

