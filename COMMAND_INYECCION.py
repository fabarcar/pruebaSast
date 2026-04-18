import os

print("=== Herramienta de diagnostico de red ===")
host = input("Ingresa el host o IP a verificar: ")

comando = "ping -n 2 " + host
os.system(comando)
