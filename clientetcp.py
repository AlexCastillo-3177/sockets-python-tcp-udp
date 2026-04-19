"""
Cliente TCP - Comunicación Bidireccional
Fundamentos de Sockets en Python
"""

import socket

HOST = '127.0.0.1'
PORT = 65432      

def iniciar_cliente():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:

        try:
            cliente.connect((HOST, PORT))
            print(f"[CLIENTE TCP] Conectado a {HOST}:{PORT}")
        except ConnectionRefusedError:
            print("[CLIENTE TCP] ERROR: No se pudo conectar. ¿Está el servidor activo?")
            return

        mensajes = [
            "Hola, servidor TCP!",
            "¿Cómo funcionan los sockets?",
            "Este es el tercer mensaje.",
        ]

        for mensaje in mensajes:
            cliente.send(mensaje.encode('utf-8'))
            print(f"[CLIENTE TCP] Mensaje enviado: '{mensaje}'")

            respuesta = cliente.recv(1024).decode('utf-8')
            print(f"[CLIENTE TCP] Respuesta recibida: '{respuesta}'")
            print("-" * 50)

    print("[CLIENTE TCP] Conexión cerrada.")

if __name__ == '__main__':
    iniciar_cliente()