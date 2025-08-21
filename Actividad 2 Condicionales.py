# Solicitar datos al usuario
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
edad = int(input("Ingrese su edad: "))
sexo = input("Ingrese su sexo (Masculino/Femenino): ")

# Evaluar edad
if edad >= 18:
    print("Es mayor de edad.")
else:
    print("Es menor de edad.")

# Evaluar sexo
if sexo.lower() == "masculino":
    print("Es un Hombre.")
else:
    print("Es una Mujer.")
