# ==========================================
# CASINO - TRABAJO PRÁCTICO N°1
# Integrantes:
# Spagnoli Máximo
# Miranda Leonela 
# Paoli Yoel
# Benítez Matías
# ==========================================

import os
import random


# ==========================================
# VARIABLES GLOBALES PARA REPORTES
# ==========================================

# ----- MENOR MAYOR -----

nombreMenorMayor = ""
jugadasMenorMayor = 0
mayorRachaMenorMayor = 0

# ----- NÚMERO SECRETO -----

nombreNumeroSecreto = ""
jugadasNumeroSecreto = 0
ganadasNumeroSecreto = 0
perdidasNumeroSecreto = 0

# ----- PAR O IMPAR -----

nombreParImpar = ""
jugadasParImpar = 0
ganadasParImpar = 0
perdidasParImpar = 0


# ==========================================
# LIMPIAR PANTALLA
# ==========================================

def limpiarPantalla():

    os.system("cls" if os.name == "nt" else "clear")


# ==========================================
# CARTEL INICIAL
# ==========================================

def mostrarCartelInicio():

    limpiarPantalla()

    print("""
██████████████████████████████████████████████████████████████████████
██                                                                  ██
██   ⚠️  LOS JUEGOS DE APUESTA ESTÁN PROHIBIDOS PARA MENORES ⚠️     ██
██                                                                  ██
██        EL JUEGO COMPULSIVO ES PERJUDICIAL PARA LA SALUD          ██
██                                                                  ██
██████████████████████████████████████████████████████████████████████
""")

    input("Presione ENTER para continuar...")

    limpiarPantalla()


# ==========================================
# MENÚ PRINCIPAL
# ==========================================

def mostrarMenu():

    print("===================================")
    print("           MENÚ PRINCIPAL")
    print("===================================")

    print("A. Juego del menor-mayor")
    print("B. Adivinar el número secreto")
    print("C. Blackjack")
    print("D. Par o impar")
    print("E. Reporte")
    print("F. Salir del programa")

    print("===================================")


# ==========================================
# JUEGO MENOR - MAYOR
# ==========================================

def juegoMenorMayor():

    global nombreMenorMayor
    global jugadasMenorMayor
    global mayorRachaMenorMayor

    limpiarPantalla()

    print("===================================")
    print("       JUEGO MENOR - MAYOR")
    print("===================================\n")

    nombreJugador = input("Ingrese el nombre del jugador: ")
    nombreMenorMayor = nombreJugador
    jugadasMenorMayor = jugadasMenorMayor + 1
    racha = 0
    numeroActual = random.randint(1, 1000)
    continuar = True

    while continuar == True:
        print("\nNúmero actual:", numeroActual)
        opcion = input(
            "Ingrese 'Mayor' o 'Menor': "
        ).lower()
        while opcion != "mayor" and opcion != "menor":
            opcion = input(
                "ERROR. Ingrese 'Mayor' o 'Menor': "
            ).lower()
        siguienteNumero = random.randint(1, 1000)
        print("Siguiente número:", siguienteNumero)
        if opcion == "mayor" and siguienteNumero > numeroActual:
            racha = racha + 1
            print("¡ACERTASTE!")
            print("Racha actual:", racha)
            numeroActual = siguienteNumero
        elif opcion == "menor" and siguienteNumero < numeroActual:
            racha = racha + 1
            print("¡ACERTASTE!")
            print("Racha actual:", racha)
            numeroActual = siguienteNumero
        else:
            print("\n===================================")
            print("          FIN DEL JUEGO")
            print("===================================")
            print("Jugador:", nombreJugador)
            print("Racha obtenida:", racha)
            continuar = False
    if racha > mayorRachaMenorMayor:
        mayorRachaMenorMayor = racha

    input("\nPresione ENTER para volver al menú...")

    limpiarPantalla()


# ==========================================
# JUEGO NÚMERO SECRETO
# ==========================================

def juegoNumeroSecreto():

    global nombreNumeroSecreto
    global jugadasNumeroSecreto
    global ganadasNumeroSecreto
    global perdidasNumeroSecreto

    limpiarPantalla()

    print("===================================")
    print("         NÚMERO SECRETO")
    print("===================================\n")

    nombreJugador = input("Ingrese el nombre del jugador: ")
    nombreNumeroSecreto = nombreJugador
    jugadasNumeroSecreto = jugadasNumeroSecreto + 1
    numeroSecreto = random.randint(1, 100)
    intentosMaximos = 6
    intentos = 0
    adivino = False

    while intentos < intentosMaximos and adivino == False:
        restantes = intentosMaximos - intentos
        print("\nIntentos restantes:", restantes)
        numeroJugador = -1
        entrada = ""
        while (numeroJugador < 1) or (numeroJugador > 100):
            entrada = input("Ingrese su predicción: ")
            if entrada.isdigit():
                numeroJugador = int(entrada)
                if (numeroJugador < 1) or (numeroJugador > 100):
                    print("El número debe ser entre 1 y 100")
            else:
                print("Ingrese un número válido")
        intentos +=  1
        if numeroJugador == numeroSecreto:
            adivino = True
            ganadasNumeroSecreto += 1
            print("\n===================================")
            print("            GANASTE")
            print("===================================")
            print("Adivinaste el número.")
            print("Intentos utilizados:", intentos)
        else:
            if numeroJugador < numeroSecreto:
                print("El número secreto es MAYOR.")
            else:
                print("El número secreto es MENOR.")
    if adivino == False:
        perdidasNumeroSecreto += 1

        print("\n===================================")
        print("            PERDISTE")
        print("===================================")

        print("El número secreto era:", numeroSecreto)

    input("\nPresione ENTER para volver al menú...")

    limpiarPantalla()


# ==========================================
# BLACKJACK
# ==========================================

def juegoBlackjack():

    limpiarPantalla()

    print("===================================")
    print("          BLACKJACK")
    print("===================================\n")

    print("JUEGO EN CONSTRUCCIÓN")

    input("\nPresione ENTER para volver al menú...")

    limpiarPantalla()


# ==========================================
# PAR O IMPAR
# ==========================================

def juegoParImpar():

    global nombreParImpar
    global jugadasParImpar
    global ganadasParImpar
    global perdidasParImpar

    limpiarPantalla()

    print("===================================")
    print("          PAR O IMPAR")
    print("===================================\n")

    nombreJugador = input("Ingrese el nombre del jugador: ")
    nombreParImpar = nombreJugador
    jugadasParImpar = jugadasParImpar + 1
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    suma = dado1 + dado2

    opcion = input(
        "Ingrese 'Par' o 'Impar': "
    ).lower()

    while opcion != "par" and opcion != "impar":
        opcion = input(
            "ERROR. Ingrese 'Par' o 'Impar': "
        ).lower()
    print("\nDado 1:", dado1)
    print("Dado 2:", dado2)
    print("Suma:", suma)
    if suma % 2 == 0 and opcion == "par":
        ganadasParImpar = ganadasParImpar + 1
        print("\n¡GANASTE!")
    elif suma % 2 != 0 and opcion == "impar":
        ganadasParImpar = ganadasParImpar + 1
        print("\n¡GANASTE!")
    else:
        perdidasParImpar = perdidasParImpar + 1
        print("\nPERDISTE")

    input("\nPresione ENTER para volver al menú...")

    limpiarPantalla()


# ==========================================
# REPORTE
# ==========================================

def mostrarReporte():

    limpiarPantalla()

    print("===================================")
    print("             REPORTE")
    print("===================================\n")

    # --------------------------
    # MENOR MAYOR
    # --------------------------

    print("----- MENOR - MAYOR -----")

    print("Jugador:", nombreMenorMayor)
    print("Cantidad de veces jugadas:",jugadasMenorMayor)

    print("Mayor racha alcanzada:",mayorRachaMenorMayor)

    # --------------------------
    # NÚMERO SECRETO
    # --------------------------

    print("\n----- NÚMERO SECRETO -----")

    print("Jugador:", nombreNumeroSecreto)

    print("Cantidad de veces jugadas:",jugadasNumeroSecreto)

    print("Cantidad de veces ganadas:",ganadasNumeroSecreto)

    print("Cantidad de veces perdidas:",perdidasNumeroSecreto)

    # --------------------------
    # PAR O IMPAR
    # --------------------------

    print("\n----- PAR O IMPAR -----")

    print("Jugador:", nombreParImpar)

    print("Cantidad de veces jugadas:",jugadasParImpar)

    print("Cantidad de veces ganadas:",ganadasParImpar)

    print("Cantidad de veces perdidas:",perdidasParImpar)

    input("\nPresione ENTER para volver al menú...")

    limpiarPantalla()


# ==========================================
# SALIR DEL PROGRAMA
# ==========================================

def salirPrograma():

    limpiarPantalla()

    print("""
=========================================
Gracias por jugar
No apueste, juegue por diversión
=========================================
""")

    input("Presione ENTER para salir...")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

def main():

    opcion = ""

    mostrarCartelInicio()

    while opcion != "F":
        mostrarMenu()
        opcion = input(
            "Seleccione una opción: "
        ).upper()
        limpiarPantalla()
        if opcion == "A":
            juegoMenorMayor()
        elif opcion == "B":
            juegoNumeroSecreto()
        elif opcion == "C":
            juegoBlackjack()
        elif opcion == "D":
            juegoParImpar()
        elif opcion == "E":
            mostrarReporte()
        elif opcion == "F":
            salirPrograma()
        else:
            print("Opción inválida.\n")


# ==========================================
# EJECUCIÓN
# ==========================================

main()