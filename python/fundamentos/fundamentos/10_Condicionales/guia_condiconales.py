# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad
#(18+). Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.
año_nacimiento = int(input("Ingresa año de nacimiento:"))
año_actual = 2026
Edad = año_actual -año_nacimiento
if Edad >=18:
     print(f"Mayor de edad: {Edad}")
elif Edad < 18 and Edad >= 0:
      print(f"Menor de edad : {Edad}")
else:
     print("Edad no valida")



