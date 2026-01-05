"""
Servidor_PRY - Recibe el dataset completo y lo almacena.
"""
from socket import *
import json
import pandas as pd

# Crear socket TCP
socket_servidor = socket(AF_INET, SOCK_STREAM)

# Asociar puerto
socket_servidor.bind(('', 10000))
socket_servidor.listen()

print("Servidor escuchando en el puerto 10000...")

while True:
    socket_conexion, direccion = socket_servidor.accept()
    print("Cliente conectado:", direccion)

    # Acumular los bytes recibidos para reconstruir el archivo JSON
    datos = b''
    while True:
        parte = socket_conexion.recv(4096)
        if not parte:
            break
        datos += parte
    
    try:
        # Decodificar
        datos_str = datos.decode('utf-8')
        datos_json = json.loads(datos_str)

        # Convertir los datos en un DataFrame y guardar en CSV
        df_final = pd.DataFrame(datos_json)
        df_final.to_csv('servidor_dataset.csv', index=False)

        print("Datos guardados existosamente")

    except Exception as e:
        print(f'Error al procesar los datos: {e}')

    socket_conexion.close()