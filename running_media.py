#!/bin/bin/python3

import os
import sys
import heapq

def runningMedian(a):
    # Min-Heap para la mitad superior (numeros mas grandes)
    min_heap = []
    # Max-Heap para la mitad inferior (numeros mas pequenos)
    # Guardamos los numeros negativos para simular un Max-Heap usando heapq
    max_heap = []
    
    resultados = []
    
    for numero in a:
        # Paso 1: Insercion inicial
        # Si el max_heap esta vacio o el numero es menor que el maximo de los bajitos
        if not max_heap or numero <= -max_heap[0]:
            heapq.heappush(max_heap, -numero) # Guardamos negativo
        else:
            heapq.heappush(min_heap, numero)
            
        # Paso 2: Balancear los heaps si la diferencia de tamano es mayor a 1
        if len(max_heap) > len(min_heap) + 1:
            # Pasamos el mayor de los bajitos al grupo de los altos
            elemento_extra = -heapq.heappop(max_heap)
            heapq.heappush(min_heap, elemento_extra)
        elif len(min_heap) > len(max_heap) + 1:
            # Pasamos el menor de los altos al grupo de los bajitos
            elemento_extra = heapq.heappop(min_heap)
            heapq.heappush(max_heap, -elemento_extra)
            
        # Paso 3: Calcular la mediana segun los tamanos
        if len(max_heap) == len(min_heap):
            # Tamanos iguales: promedio de ambas raices
            mediana = (-max_heap[0] + min_heap[0]) / 2.0
        elif len(max_heap) > len(min_heap):
            # Max-heap tiene mas elementos
            mediana = float(-max_heap[0])
        else:
            # Min-heap tiene mas elementos
            mediana = float(min_heap[0])
            
        resultados.append(mediana)
        
    return resultados

# --- PROCESAR MULTIPLES CASOS SEPARADOS POR RENGLON ---
if __name__ == '__main__':
    nombre_archivo = "input_running_median.txt"
    
    if not os.path.exists(nombre_archivo):
        print(f"Error: Crea un archivo llamado '{nombre_archivo}' antes de ejecutar el programa.")
        sys.exit(1)
        
    # 1. LEER todo el archivo linea por linea
    with open(nombre_archivo, "r") as f_in:
        lineas = f_in.readlines()

    casos = []
    caso_actual = []
    
    # 2. SEPARAR las lineas en casos individuales usando los renglones vacios
    for linea in lineas:
        linea_limpia = linea.strip()
        
        if linea_limpia == "":
            # Si encontramos un renglon vacio y teniamos datos guardados, cerramos el caso actual
            if caso_actual:
                casos.append(caso_actual)
                caso_actual = []
        else:
            caso_actual.append(int(linea_limpia))
            
    # No olvidar agregar el ultimo caso si el archivo no termina en renglon vacio
    if caso_actual:
        casos.append(caso_actual)

    # 3. PROCESAR cada caso de prueba y escribir los resultados
    with open("output_running_median.txt", "w") as f_out:
        for idx, datos_caso in enumerate(casos):
            # El primer numero de cada caso nos dice cuantos elementos vienen despues
            a_count = datos_caso[0]
            # Tomamos solo los elementos correspondientes (del indice 1 en adelante)
            a = datos_caso[1:a_count + 1]
            
            # Ejecutamos el algoritmo para este caso
            result = runningMedian(a)
            
            # Escribimos un encabezado para identificar el caso en el archivo de salida
            f_out.write(f"--- CASO DE PRUEBA {idx + 1} ---\n")
            f_out.write('\n'.join(map(str, result)))
            f_out.write('\n\n') # Renglon vacio para separar del siguiente caso

    print("Proceso terminado con exito. Revisa el archivo 'output_running_median.txt'.")