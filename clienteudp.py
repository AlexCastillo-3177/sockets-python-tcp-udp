"""
Cliente UDP - Comunicación sin Conexión
Fundamentos de Sockets en Python
"""

import socket

HOST = '127.0.0.1'  
PORT = 65433        

def iniciar_cliente():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as cliente:

        cliente.settimeout(3)

        mensajes = [
            "Hola desde UDP!",
            "UDP no necesita conexión previa.",
            "Cada datagrama viaja de forma independiente.",
        ]

        for mensaje in mensajes:
            cliente.sendto(mensaje.encode('utf-8'), (HOST, PORT))
            print(f"[CLIENTE UDP] Mensaje enviado: '{mensaje}'")

            try:
                respuesta, servidor = cliente.recvfrom(1024)
                print(f"[CLIENTE UDP] Respuesta de {servidor}: '{respuesta.decode('utf-8')}'")
            except socket.timeout:
                print("[CLIENTE UDP] TIMEOUT: El servidor no respondió.")

            print("-" * 50)

    print("[CLIENTE UDP] Socket cerrado.")

if __name__ == '__main__':
    iniciar_cliente()