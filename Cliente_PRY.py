"""
Cliente_PRY - Envia resultados, clima y altitud al servidor
"""

from socket import *
import pandas as pd
import json

host = 'localhost'
port = 10000

try:
    # Cargar el dataset generado
    df_final = pd.read_csv('dataset_final_f1.csv')

    # Preparar los datos para el envío: Convertir a JSON
    datos = df_final.to_dict("records")
    texto = json.dumps(datos, default=str)

    # Crear socket
    cliente = socket(AF_INET, SOCK_STREAM)
    cliente.connect((host, port))
    print("Conectado al servidor")

    # Enviar los datos
    cliente.sendall(texto.encode('utf-8'))
    print("Datos enviados correctamente")

    cliente.close()

except Exception as e:
    print(f'Error: {e}')
