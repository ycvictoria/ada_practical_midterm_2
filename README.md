# ADA Practical Midterm 2

Repositorio con la solución de dos ejercicios de algoritmos y estructuras de datos.

## Ejercicios

| # | Problema | Archivo | Entrada | Salida |
|---|----------|---------|---------|--------|
| 1 | Running Median | `running_media.py` | `input_running_median.txt` | `output_running_median.txt` |
| 2 | Is a Binary Search Tree? | `is_a_binary_search_tree.py` | `input_binary_search_tree.txt` | `output_binary_search_tree.txt` |

---

## 1. Running Median

Dado un flujo de enteros, calcular la mediana después de insertar cada número.

### Enfoque

Se mantienen dos heaps balanceados:

- **Max-heap** (`max_heap`): mitad inferior de los valores (simulada con negativos en `heapq`).
- **Min-heap** (`min_heap`): mitad superior de los valores.

Tras cada inserción se rebalancean para que la diferencia de tamaños sea a lo sumo 1. La mediana es:

- el promedio de ambas raíces, si los heaps tienen el mismo tamaño;
- la raíz del heap más grande, en caso contrario.

### Formato de entrada

Casos separados por una línea en blanco. En cada caso:

1. Primera línea: cantidad de elementos `n`.
2. Siguientes `n` líneas: un entero por línea.

### Ejecución

```bash
python running_media.py
```

### Complejidad

| Recurso | Complejidad | Justificación |
|---------|-------------|----------------|
| Tiempo | **O(n log n)** | Por cada uno de los `n` elementos: `heappush` / `heappop` cuestan O(log n). |
| Espacio | **O(n)** | Ambos heaps almacenan en conjunto los `n` elementos. |

Por operación individual (insertar + mediana): **O(log n)** tiempo y **O(1)** espacio adicional.

---

## 2. Is a Binary Search Tree?

Determinar si un árbol binario es un Binary Search Tree (BST) válido: para todo nodo, todos los valores del subárbol izquierdo son estrictamente menores y todos los del derecho estrictamente mayores.

### Enfoque

Recorrido recursivo con rangos `[min, max)`:

1. El valor del nodo actual debe cumplir `min < data < max`.
2. El hijo izquierdo se valida con rango `[min, data)`.
3. El hijo derecho se valida con rango `[data, max)`.

Un árbol vacío se considera BST válido.

### Formato de entrada

Casos separados por una línea en blanco. Cada caso es **una sola línea** con los nodos en **orden por niveles** (level-order), separados por espacios. Usar `-1` para hijos nulos.

Ejemplos incluidos en `input_binary_search_tree.txt`:

```
4 2 6 1 3 5 7

3 2 5 1 4

10 5 20 -1 -1 9 25
```

| Caso | Árbol | Resultado |
|------|--------|-----------|
| 1 | `4` con hijos `2,6` y nietos `1,3,5,7` | `True` (BST válido) |
| 2 | `3` con `2,5` y `1,4` a la izquierda | `False` (`4` está a la izquierda de `3`) |
| 3 | `10` con derecha `20` y nieto `9` | `False` (`9` está a la derecha de `10`) |

### Ejecución

```bash
python is_a_binary_search_tree.py
```

### Complejidad

| Recurso | Complejidad | Justificación |
|---------|-------------|----------------|
| Tiempo | **O(n)** | Cada nodo se visita exactamente una vez. |
| Espacio | **O(h)** | Profundidad de la pila de recursión; `h` es la altura del árbol. En el peor caso (árbol degenerado) `h = n` → **O(n)**. En un árbol balanceado, `h = log n` → **O(log n)**. |

La construcción del árbol desde la lista (`construir_arbol`) también es **O(n)** en tiempo y espacio.

---

## Resumen de complejidades

| Ejercicio | Tiempo | Espacio |
|-----------|--------|---------|
| Running Median | O(n log n) | O(n) |
| Is a Binary Search Tree? | O(n) | O(h) ⊆ O(n) |
