# hola_mundo.py


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print("Hola, mundo")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"

# a) Usando comas
print("Hola,", nombre)

# b) Usando +
print("Hola, " + nombre)


# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156

# a) Usando comas
print("Hola", numero, "!",)

# b) Usando +
# BONUS: Corrige el error con conversión de tipos si aparece.
print("Hola " + str(numero) + "!")


# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"
comidafav = "Piña"

# a) Con .format()
print("Me encanta comer {} e {}".format(comida1, comida2))

# b) Con f-string
print(f"Me encanta comer {comida1} e {comida2}")


# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(f"""Me encanta comer {comida1.upper()} e {comida2.upper()}!
      Aunque me gusta mas la {comidafav.lower()}.""")

#Desafio extra
#Una lista con las letras separadas de la palabra "Parangaricutirimicuaro"
#CREA 4 VARIABLES CON PALABRAS UTILIZANDO LAS LETRAS
#de una lista. (Utilizando posiciones).
#Uniendolas en una frase final 
#Crear ejemplo: "Acuario"

# 1. Lista con las letras separadas de "Parangaricutirimicuaro"
letras = [
    'P', 'a', 'r', 'a', 'n', 'g', 'a', 'r', 'i', 'c', 'u', 
    't', 'i', 'r', 'i', 'm', 'i', 'c', 'u', 'a', 'r', 'o'
]

mi = letras[15].upper() + letras[14]
gato = letras[5] + letras[6] + letras[11] + letras[21]
comia = letras [9] + letras [21] + letras [15] + letras [16] + letras [1]
pan = letras[0] + letras[1] + letras [4]

frase_final = f"{mi} {gato} {comia} {pan}."
print("Frase final:", frase_final)
