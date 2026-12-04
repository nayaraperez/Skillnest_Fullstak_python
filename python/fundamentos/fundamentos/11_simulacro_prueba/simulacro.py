# # Mensaje inicial
# nombre = "Alex"
# print("Hola", nombre)

# if 8 > 3:
#     pass

# import random
# n = random.randint(5, 10)
# dia = random.choice(["lunes", "viernes"])
# print(n)
# print(dia)

# for n in range(1, 4):
#     print(n)

#     print(int(7.9), float(3), type("5"))

# texto = "PYTHON web"
# print(texto.lower().replace("web", "3").upper())

# palabra = "banana"
# print(palabra.count("a"), palabra.find("na"), palabra[0])

# print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())


# datos = [4, 8, 12]
# datos[1] = 10
# datos.append(20)
# datos.pop(0)
# print(datos)


# matriz = [[2, 4, 6], [7, 8, 9]]
# print(matriz[1] [2])


# a = [1, 2] * 2 + [3]
# print(a[1:4])


# t = (2, 4)
# t = t + (6,)
# print(t)



# p = {"nombre": "Sol", "edad": 16}
# print("edad" in p, p.get("curso", "Sin curso"), len(p))



# a = {"x": 1}
# b = a.copy()
# b.update({"x": 2})
# a.clear()
# print(len(a), b["x"])



# archivo = "Informe FINAL.PY".lower()
# partes = archivo.split(" ")
# nombre = "_".join(partes)
# if nombre.endswith(".py"):
#     print(nombre)
# else:
#     print("Inválido")


# nombres = ["Ana", "Luis", "Eva"]
# nombres.reverse()
# if nombres.index("Ana") == 2:
#     print(nombres[0])
# else:
#     print("Ana")



# t = (9, 3, 6)
# a = [9, 3, 6]
# b = sorted(a)
# a.sort(reverse=True)
# if sum(t) == 18 and max(t) - min(t) == 6:
#     print(b[0], a[0], t[:2])
# else:
#     print("Error")




# codigo = "AB12"
# if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
#     print("Válido")
# elif codigo.isdigit() or codigo.islower():
#     print("Revisar")
# else:
#     print("Inválido")


# usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
# u = usuarios["u1"]
# if u["edad"] >= 18 and "Python" in u["cursos"]:
#     print(u["cursos"][1])
# else:
#     print("Sin acceso")


# stock = {"a": 2, "b": 4, "c": 1}
# x = stock.pop("b")
# del stock["c"]
# if "b" not in stock and x == 4:
#     print(len(stock))
# else:
#     print(0)



# n = 25
# if n > 10:
#     print("A")
# if n > 20:
#     print("B")
# elif n > 5:
#     print("C")
# else:
#     print("D")


# edad = 18
# if edad >= 18:
#     print("Mayor de edad")
# else:
#     print("Menor de edad")



# codigo = "PY2026"
# if codigo == "PY2026":
#     print("Correcto")
# else:
#     print("Incorrecto")



# nota = float(input("Nota: "))
# if nota >= 4.0:
#     print("Aprobado")
# else:
#     print("Reprobado")



# niveles = ("básico", "medio")
# niveles = (niveles[0],) + ("avanzado",)
# if niveles[1] == "avanzado":
#     print(niveles)



# cantidad = 3
# if cantidad > 0:
#     print("Productos: " + str(cantidad))
# else:
#     print("Sin productos")



# a = float(input("Nota 1: "))
# b = float(input("Nota 2: "))

# notas = []
# notas.append(a)
# notas.append(b)

# prom = (notas[0] + notas[1]) / len(notas)

# if prom >= 4:
#     print("Aprobado")
# else:
#     print("Reprobado")



# archivo = input("Archivo: ").lower()
# if archivo.endswith(".py") and len(archivo) > 3:
#     print("Archivo Python")
# else:
#     print("Archivo inválido")


# tienda = {"productos": ["pan", "leche", "arroz"]}
# p = input("Producto: ").lower()
# productos = tienda["productos"]
# if p in productos:
#     pos = productos.index(p)
#     print(f"Posición: {pos}")
# else:
#     print("No disponible")



# Soliciten el nombre y tres notas decimales. 
# Guarden las notas en una lista. Si alguna está fuera de 1.0 a 7.0 inclusive,
# informen que los datos no son válidos y no calculen resultados. Si son válidas, 
# calculen el promedio, la nota mayor y la menor. Clasifiquen el promedio sin redondearlo previamente: 
# sobresaliente desde 6.0; aprobado desde 4.0 hasta menos de 6.0; reprobado por debajo de 4.0. Muestren nombre, 
# promedio con dos decimales, mayor, menor y clasificación con f-strings.

# Supongan entradas numéricas decimales ordinarias (no infinitos ni NaN).
# Ejemplo: Sol, 5.0, 6.0, 7.0 → Promedio 6.00; mayor 7.0; menor 5.0; Sobresaliente.
# Prueben también 4.0, 4.0, 4.0 y 0.9, 5.0, 6.0.

# nombre = input("Escribe tu nombre aquí: ")
# n1 = float(input("Ingresa tu primera nota: "))
# n2 = float(input("Ingresa tu segunda nota: "))
# n3 = float(input("Ingresa tu tercera nota: "))

# notas = [n1, n2, n3]

# if (
#     notas[0] < 1.0 or notas[0] > 7.0
#     or notas[1] < 1.0 or notas[1] > 7.0
#     or notas[2] < 1.0 or notas[2] > 7.0
# ):
#     print("Ingrese valores validos")

# else: 
#     promedio = sum(notas) / len(notas)
#     mayor = max(notas)
#     menor = min(notas)

#     if promedio >= 6.0: 
#         print(f"Nombre: {nombre}, Promedio: {promedio:.2f}, Mayor nota: {mayor}, menor nota: {menor}, Clasificación: Sobresaliente.")
#     elif promedio >= 4.0 and promedio < 6.0: 
#         print(f"Nombre: {nombre}, Promedio: {promedio:.2f}, Mayor nota: {mayor}, menor nota: {menor}, Clasificación: Aprobado.")
#     elif promedio < 4.0: 
#         print(f"Nombre: {nombre}, Promedio: {promedio:.2f}, Mayor nota: {mayor}, menor nota: {menor}, Clasificación: Reprobado.")



nombre = input("Ingrese el nombre del estudiante: ").strip().title()
nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
notas = [nota1, nota2, nota3]
if nombre == "":
    print("Error: El nombre no puede estar vacío.")
elif (
    notas[0] < 1.0 or notas[0] > 7.0
    or notas[1] < 1.0 or notas[1] > 7.0
    or notas[2] < 1.0 or notas[2] > 7.0
):
    print("Los datos no son válidos.")
else:
    promedio = sum(notas) / len(notas)
    mayor = max(notas)
    menor = min(notas)
    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"
    print(f"{nombre} → Promedio: {promedio:.2f}; Mayor: {mayor}; Menor: {menor}; {clasificacion}.")




nombre = input("Ingresa tu nombre: ")
edad = int(input("Ingresa tu edad: "))
categoria = input("Ingresa tu categoría: ").lower()
inscripcion = input("¿Tienes inscripción? (si/no): ").lower()
codigo = input("Ingresa tu código: ")

datos = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}

categorias_permitidas = ("estudiante", "expositor")

if datos["edad"] < 15 or datos["edad"] > 99:
    print("Error: Edad no permitida.")
elif datos["categoria"] not in categorias_permitidas:
    print("Error: Categoría no permitida.")
elif datos["inscripcion"] != "si":
    print("Error: No cuenta con inscripción válida.")
elif len(datos["codigo"]) != 6 or not datos["codigo"].isalnum() or datos["codigo"][0:2] != "LV":
    print("Error: El código ingresado no es válido.")
else:
    print(f"Acceso autorizado: {datos['nombre']}")