"""
Servidor UDP - Comunicación sin Conexión
Fundamentos de Sockets en Python
"""

import socket

HOST = '127.0.0.1'
PORT = 65433      

def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as servidor:

        servidor.bind((HOST, PORT))
        print(f"[SERVIDOR UDP] Escuchando en {HOST}:{PORT}...")

        while True:
            datos, direccion_cliente = servidor.recvfrom(1024)
            mensaje = datos.decode('utf-8')
            print(f"[SERVIDOR UDP] Mensaje recibido de {direccion_cliente}: '{mensaje}'")

            respuesta = f"Echo UDP: '{mensaje}'"
            servidor.sendto(respuesta.encode('utf-8'), direccion_cliente)
            print(f"[SERVIDOR UDP] Respuesta enviada a {direccion_cliente}: '{respuesta}'")

if __name__ == '__main__':
    iniciar_servidor()