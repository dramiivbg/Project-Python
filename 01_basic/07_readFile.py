import os
import json

if os.path.exists("01_basic/file.txt"):
    with open("01_basic/file.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())
else:
    with open("01_basic/file.txt", "w", encoding="utf-8") as file:
        file.write("Hola, este es un archivo de ejemplo.\n")
        file.write("Puedes escribir varias líneas en él.\n")
        file.write("¡Disfruta trabajando con archivos en Python!\n")

productos = [
    {"nombre": "Producto 1", "precio": 10.99},
    {"nombre": "Producto 2", "precio": 19.99},
    {"nombre": "Producto 3", "precio": 5.49},
    {"nombre": "Producto 4", "precio": 29.99},
]

def guardar_productos_en_json(productos, nombre_archivo):
    with open(nombre_archivo, "w", encoding="utf-8") as file:
        json.dump(productos, file)

if os.path.exists("01_basic/file.json"):
    with open("01_basic/file.json", "r", encoding="utf-8") as file:
        # if(len(file.read()) > len(productos)):
        #     guardar_productos_en_json(productos, "01_basic/file.json")
            
        for line in file:
            print(line.strip())
else:
    guardar_productos_en_json(productos, "01_basic/file.json")

