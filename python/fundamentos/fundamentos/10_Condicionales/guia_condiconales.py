# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y 
# muestra si es mayor de edad
#(18+). Si tiene menos de 18, indica cuántos años le 
# faltan para la mayoría de edad.
año_nacimiento = int(input("Ingresa año de nacimiento:"))
año_actual = 2026
Edad = año_actual - año_nacimiento
if Edad >=18:
     print(f"Mayor de edad: {Edad}")
elif Edad < 18 and Edad > 0:
      print(f"Menor de edad : {Edad}")
else:
     print("Edad no valida")


# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada.
#  Si el total supera los $100, aplica un 15% de descuento. 
# Muestra el subtotal, el descuento aplicado y el total final.

precio = float(input("Ingresa el precio del producto:"))
cantidad = int(input("Ingresa la cantidad comprada:"))
subtotal = precio * cantidad
if subtotal > 100:
    descuento = subtotal * 0.15
else:
    descuento = 0
total_final = subtotal - descuento
print(f"Subtotal: ${subtotal}")
print(f"Descuento aplicado: ${descuento}")
print(f"Total final: ${total_final}")


# 8. Validación de Contraseña
# Define una contraseña en una variable. Pide al usuario que 
# la intente adivinar. Tienes un máximo de 3 intentos; 
# si falla los 3, bloquea el acceso.

contraseña_guardada = "python2026"
contraseña_ingresada = input("Ingresa la contraseña (Intento 1 de 3):")
if contraseña_ingresada == contraseña_guardada:
    print("Acceso concedido: Contraseña correcta")
else:
    print("Contraseña incorrecta")
    contraseña_ingresada = input("Ingresa la contraseña (Intento 2 de 3):")
    if contraseña_ingresada == contraseña_guardada:
        print("Acceso concedido: Contraseña correcta")
    else:
        print("Contraseña incorrecta")
        contraseña_ingresada = input("Ingresa la contraseña (Intento 3 de 3):")
        if contraseña_ingresada == contraseña_guardada:
            print("Acceso concedido: Contraseña correcta")
        else:
            print("Acceso denegado: Se acabaron tus 3 intentos")
