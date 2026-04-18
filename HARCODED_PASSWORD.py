admin_user = "admin"
admin_password = "Test1234"

print("=== Panel de administracion ===")
usuario = input("Usuario: ")
clave = input("Contrasena: ")

if usuario == admin_user and clave == admin_password:
    print("Acceso concedido al panel de administracion")
else:
    print("Acceso denegado")
