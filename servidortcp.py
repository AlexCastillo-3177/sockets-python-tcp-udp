"""
Servidor TCP - Comunicación Bidireccional
Fundamentos de Sockets en Python
"""

import socket

HOST = '127.0.0.1'  
PORT = 65432        

def iniciar_servidor():
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:

        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        servidor.bind((HOST, PORT))

        servidor.listen(5)
        print(f"[SERVIDOR TCP] Escuchando en {HOST}:{PORT}...")

        while True:
            conexion, direccion = servidor.accept()
            print(f"[SERVIDOR TCP] Conexión aceptada de {direccion}")

            with conexion:
                while True:
                    datos = conexion.recv(1024)
                    if not datos:
                        print(f"[SERVIDOR TCP] Cliente {direccion} desconectado.")
                        break

                    mensaje = datos.decode('utf-8')
                    print(f"[SERVIDOR TCP] Mensaje recibido: '{mensaje}'")

                    respuesta = f"Echo TCP: '{mensaje}'"
                    conexion.send(respuesta.encode('utf-8'))
                    print(f"[SERVIDOR TCP] Respuesta enviada: '{respuesta}'")

if __name__ == '__main__':
    iniciar_servidor()