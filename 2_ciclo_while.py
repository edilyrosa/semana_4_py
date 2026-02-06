
#& *******************WHILE
# Repite un bloque de código mientras una condición lógica sea verdadera.
# Sintaxis:
# Definicion inicial del iterador  🚩
# while condición:
#     # bloque de código a repetir
#     # actualizacion del iterador 🚩

#! 🚩🚩🚩👀🤯❌ Si no modificas una variable DENTRO del while que termina la condición,
#! puede generar un bucle infinito.

i = 1
while i <= 5:
    print(f'valor de i: {i}') # → f' {var}' Sintaxis de formato de interpolacion.
    i+=1

tupla = 1, 2, '3', False
indice = 0  # Empezamos en la primera posición

# El ciclo dura hasta que el índice sea igual al largo de la tupla
while indice < len(tupla):
    print(tupla[indice])
    indice += 1  # Incrementamos para pasar al siguiente elemento
    
    
# Definición de colores (Códigos ANSI)
VERDE = "\033[32m"
AZUL = "\033[34m"
CYAN = "\033[36m"
ROJO = "\033[31m"
AMARILLO = "\033[33m"
RESET = "\033[0m"       #Limpiar el formato y devolver la terminal a su estado original
while True:
    print(f"\n{AZUL}--- MENÚ DE OPCIONES ---{RESET}")
    print("1. Ver perfil")
    print("2. Cargar datos")
    print("3. Visualización")
    print("4. Salir")
    
    opcion = input(f"\n{CYAN}Por favor, digite una opción {{1-4}}: {RESET}")

    match opcion:
        case 'a' | 'b' | 'c':
            print(f"{ROJO}NADA DE LETRAS !!! 😡...{RESET}")
        case '1':
            print(f"{VERDE}>>> Viendo perfil...{RESET}")
        case '2':
            print(f"{VERDE}>>> Datos cargados.{RESET}")
        case '3':
            print(f"{VERDE}>>> Visualización preparada.{RESET}")
        case '4':
            print(f"{ROJO}Saliendo del programa...{RESET}")
            break
        case _:
            print(f"{AMARILLO}⚠️ Error: Opción no válida. Intente de nuevo.{RESET}")

#? QUE PASARA?
# digitada la opcion dARA la respuesta de cada CASE y volvera a mostrar las opciones, pues esta en un loop infinito
# a menos que digites "4", cuya opcion ROMPE con BREAK la iteracion infinita del loop



#& *****************************************FIN*****************************************
#? ir a: 3_ejercicio_lista.py


