usuario = input("ingrese su nombre de usuario:")
contraseña = input("ingrese su contraseña:")


if usuario == "admin":
    print("acceso concedido")
    
elif contraseña == "Python123":
    print(" acceso concedido") 

else:
    print("acceso denegado. usuario o contraseña incorrecta")
