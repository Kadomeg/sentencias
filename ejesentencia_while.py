contrasenia=input("Ingrese una contraseña: ")
while len(contrasenia)<8:
    print("La contraseña debe tener al menos 8 caracteres")
    contrasenia=input("Ingrese una contraseña nuevamente: ")
print("Contraseña válida")