
# FASE 5 - EVALUACION FINAL
# Problema 1

# Matriz de sesiones:
# [ID del cliente, duracion en segundos, numero de clics]

sesiones = [
    [101, 240, 12],
    [102, 40, 2],
    [103, 120, 5],
    [104, 200, 4],
    [105, 30, 10]
]


# Funcion para clasificar el nivel de compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Mostrar el informe de resultados
print("======================================")
print(" EVALUACION DE COMPROMISO DE CLIENTES")
print("======================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Duracion:", duracion, "segundos")
    print("Numero de clics:", clics)
    print("Nivel de compromiso:", nivel)
    print("--------------------------------------")
