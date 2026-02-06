

# *************************** 1. LAS LISTAS: son array, vector, arreglo, matrices.
# son colecciones ordenadas de datos, el orden es secuencial y preciso.
# Cada dato coleccionado es un elemento.
# La lista puede contener cualquier tipo de dato, incluso otras listas (matrices).
# Al elemento se accede por su posición (índice, que comienza desde 0), para:
# √ Obtenerlo, √ Reasignale valor, √ Eliminarlo... Entonces las listas son mutables.
#!❌ Acceder a una posición fuera de rango, genera un error.

# *************************** 2. TUPLAS: (tuple)
# A diferencia de las listas, son inmutables, no se pueden modificar, agregar o eliminar elementos.
# si ese es tu objetivo, haz un casting a lista.

# *************************** METODOS CONSTRUCTORES: list(mi_iletable), tuple(mi_iterable). 
# Existen metodos constructores de listas y tuplas, cuyo parametro es el iterable a comvertir.
# 💡Utilidad: hacer casting de un tipo de dato a otro por sus caracteristicas. Ejemplo: recibes 
# una tupla pero necesitas una lista para modificar sus ele, entonces haces el casting. 

#? METODOS VISTOS DE LAS LISTAS:
#⭐ Metodo append(ele): agrega su parametro al final de la lista.
#⭐ Metodo pop([index]): elimina y retorna el elemento en la posición parametro (si no se le pasa, elimina el último)
#⭐ Metodo remove(ele): elimina la primera ocurrencia del elemento parametro.
#⭐ Metododo index(ele, [start, end]): retorna el índice o posision de la primera ocurrencia del elemento parametro.

#TODO 💡💡💡💡💡💡💡💡NUEVOS METODOS:
#?⭐ Metodo insert(indice, elemento): insertar un elemento en una posición específica
lista = [1,3,4,5]
lista.insert(1, 2)
print(lista) # [1, 2, 3, 4, 5]
# El elemento que ocupaba esa posición Se desplaza junto con los otros todos se mueven un lugar hacia la derecha

#?⭐ Metodo extend(["elemento1", "elemento2"]): inserta los elementos del iterable parametro, al final de la lista que llama este metodo.
lista_dos = [6,7,8]
lista.extend(lista_dos)
print(lista, end="\n\n") # [1, 2, 3, 4, 5, 6, 7, 8]

#?⭐ Metodo sorted(lista) y su diferencia con lista.sort()
# .sort(): Modifica la original, Ordena la lista "in-place" (en el sitio) 👀→ uso: lista.sort()
# sorted(): Crea una copia y la retorna. No toca la lista original.       👀→ uso: sorted(lista)
print(sorted(lista, reverse=True)) #[8, 7, 6, 5, 4, 3, 2, 1], deberia asignarla a una VARIABLE.
print(lista)                       #[1, 2, 3, 4, 5, 6, 7, 8], no fue afectada
print(lista.sort(reverse=True))    # None                   , retorna nada, hace!!🦾
print(lista)                       #[8, 7, 6, 5, 4, 3, 2, 1], Afecto la lista! 🦾


#?⭐ Metodo map(function, iterables): itera elemento por elemento aplicandoles la funcion parametro.
# 1er parametro: la función que se aplica a cada elemento
# 2do parametro: iterable (lista, tupla...) de los elementos a procesar
# Rertorna:👀 otro iterable usando el constructor del iterable, con los elementos resultados o procesados.
def calcular_cubo(numero):
    return numero ** 3

list_cubos = list(map(calcular_cubo, lista))
print(list_cubos) #[512, 343, 216, 125, 64, 27, 8, 1]

#? ⭐ metodo filter(): parametros:
# 1er parametro: función critero para filtrar elementos, mediante condicion logica a evaluar
# 2do parametro: iterable (lista, tupla...) de los elementos a filtrar
# Rertorna:👀 otro iterable usando el constructor del iterable, con los elementos filtrados.
# 💡Utilidad: filtrar los items de productos excentos del pago de IVA.
#? 🤸🏻Ejercicio: crear una lista con solo números pares de otra lista.
pares = list(filter(lambda x: x % 2 == 0, lista))
print(pares)  # [8, 6, 4, 2]



#************************** TDD ESTRUCUTRALES: STR (CADENA DE TEXTO)
nombre = 'Edily'
print(len(nombre)) # 5 → Longitud de la cadena de texto.
print(nombre[0]) # E → Acceso por índice a una cadena de texto.
#! str sin inmutables: una vez que creado, no puedes cambiar sus caracteres
# nombre[1] = 's' INMUTABES → #! TypeError: 'str' object does not support item assignment.
# tambien los podemos recorrer con ciclos, cuyas estructuras veremos a continuacion


# ***************************** OTROS TIPOS DE COLECCIONES ITERABLES
# Existen otros tipos de colecciones en Python que también son iterables (ademas de lista, tupla y STR), como:
# diccionario, conjunto. Los veremos luego.

# TODO: A CONTINUACION CICLO WHILE. 
# ? ir a: 2_ciclo_while.py

