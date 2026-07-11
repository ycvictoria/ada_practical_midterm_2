#!/bin/bin/python3

import os
import sys

# Definicion de la estructura del nodo del arbol
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# --- FUNCION PRINCIPAL EVALUADA EN HACKERRANK ---
def check_binary_search_tree_(root):
    # Usamos una funcion helper recursiva con limites minimos y maximos
    return bst_helper(root, float('-inf'), float('inf'))

def bst_helper(node, valor_min, valor_max):
    # Un arbol vacio siempre es un BST valido
    if node is None:
        return True
        
    # El valor del nodo actual debe estar estrictamente dentro del rango permitido
    if node.data <= valor_min or node.data >= valor_max:
        return False
        
    # Revisamos los hijos cambiando los limites:
    # - Para el hijo izquierdo, el maximo permitido pasa a ser el nodo actual
    # - Para el hijo derecho, el minimo permitido pasa a ser el nodo actual
    return (bst_helper(node.left, valor_min, node.data) and 
            bst_helper(node.right, node.data, valor_max))


# --- UTILERIA PARA CONSTRUIR EL ARBOL DESDE UNA LISTA ---
def construir_arbol(lista):
    if not lista or lista[0] == -1:
        return None
        
    raiz = Node(lista[0])
    fila = [raiz]
    i = 1
    
    while fila and i < len(lista):
        nodo_actual = fila.pop(0)
        
        # Hijo izquierdo
        if i < len(lista) and lista[i] != -1:
            nodo_actual.left = Node(lista[i])
            fila.append(nodo_actual.left)
        i += 1
        
        # Hijo derecho
        if i < len(lista) and lista[i] != -1:
            nodo_actual.right = Node(lista[i])
            fila.append(nodo_actual.right)
        i += 1
        
    return raiz


# --- PROCESAR MULTIPLES CASOS SEPARADOS POR RENGLON ---
if __name__ == '__main__':
    nombre_archivo = "input_binary_search_tree.txt"
    
    if not os.path.exists(nombre_archivo):
        print(f"Error: Crea un archivo llamado '{nombre_archivo}' antes de ejecutar el programa.")
        sys.exit(1)
        
    with open(nombre_archivo, "r") as f_in:
        lineas = f_in.readlines()

    casos = []
    caso_actual = []
    
    for linea in lineas:
        linea_limpia = linea.strip()
        
        if linea_limpia == "":
            if caso_actual:
                casos.append(caso_actual)
                caso_actual = []
        else:
            # Los elementos del arbol se leen separados por espacios en una linea
            caso_actual = [int(x) for x in linea_limpia.split()]
            
    if caso_actual:
        casos.append(caso_actual)

    # Procesar cada caso y escribir los resultados
    with open("output_binary_search_tree.txt", "w") as f_out:
        for idx, datos_caso in enumerate(casos):
            raiz_arbol = construir_arbol(datos_caso)
            es_bst = check_binary_search_tree_(raiz_arbol)
            
            f_out.write(f"--- CASO DE PRUEBA {idx + 1} ---\n")
            f_out.write(f"Es un BST valido: {es_bst}\n\n")

    print("Proceso terminado con exito. Revisa el archivo 'output_binary_search_tree.txt'.")
