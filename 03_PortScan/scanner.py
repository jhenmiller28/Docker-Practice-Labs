#paraverificar si un servidor esta vivo tocando la puerta
#objetivo que el scriipt logre conectar a google con el puerto 80 HTTP
import socket
import sys
target = "Google.com"

port= 80
print(f"scaneando {target}en el puerto numero {port}")
try :
#creampos el socket ip4 tcp
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(2) # esperar un maimo de 2 segundos para la revision
    Result = s.connect_ex((target,port))

    if Result == 0 :
        print(f"puerto {port} abierto - servidor Activo")
    else :
        print(f"puerto {port} cerrado")
    s.close()
except Exception as e:
    print(f"error: {e}")
