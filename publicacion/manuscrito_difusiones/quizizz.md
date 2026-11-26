# Cuestionario Quizizz · Módulo 4: Algoritmos de Búsqueda y de Ordenamiento en C++

Este cuestionario está diseñado para evaluar con profundidad técnica y analítica los **algoritmos fundamentales de búsqueda y ordenamiento en C++**: función modular de intercambio (`swap`) y pasaje por referencia (`&`), búsqueda secuencial no ordenada vs. ordenada con corte temprano, precondiciones y mecánica de la búsqueda binaria dicotómica (O(log n)), invariantes de ordenamiento, método de la Burbuja (*Bubble Sort*) clásico y optimizado con bandera booleana (`huboIntercambio`), método de Selección Directa (*Selection Sort*) y minimización de intercambios de memoria, método de Inserción Directa (*Insertion Sort*) y la analogía de naipes, criterios de orden ascendente/descendente, análisis comparativo de complejidades temporales y trazado exhaustivo de algoritmos paso a paso.

---

**Pregunta 1: La Primitiva Modular `intercambiar` (`swap`)**  
Se necesita intercambiar los valores de dos variables enteras. Analiza el siguiente módulo:
```cpp
void intercambiar(int a, int b) {
    int aux = a;
    a = b;
    b = aux;
}
```
Si en el `main()` se invoca `intercambiar(x, y);`, ¿por qué las variables originales no se modifican?
- **Porque los parámetros se pasaron por valor; la función modificó copias locales de `x` e `y`, no las variables originales**
- Porque la variable `aux` destruye el valor de `a` antes de realizar la copia
- Porque los parámetros de la función deberían declararse como `const int&` para permitir modificación
- Porque la variable `aux` debería declararse como una referencia `int&` para propagar los cambios

---

**Pregunta 2: Búsqueda Secuencial Optimizada en Arreglos Ordenados**  
En un sistema se consulta una lista de 100 valores ordenados de menor a mayor: `[10, 20, 30, 45, 60, ...]`. Si se busca el valor `25`, ¿en qué momento se puede interrumpir la búsqueda con seguridad?
- Debe llegar obligatoriamente al final del arreglo (`índice 99`) para certificar que no existe
- En cuanto evalúa el primer elemento de la lista y comprueba que `10 != 25`
- **En cuanto encuentra el elemento `30`, porque al ser `30 > 25` es imposible que aparezca más adelante en una secuencia ascendente**
- Cuando se ha recorrido la mitad exacta del vector

---

**Pregunta 3: Precondición Ineludible de la Búsqueda Binaria**  
Se desea aplicar el algoritmo de Búsqueda Binaria sobre una colección de elementos. ¿Qué requisito previo y obligatorio deben cumplir los datos?
- El tamaño del arreglo debe ser estrictamente una potencia de dos (2ᵏ)
- **El arreglo debe encontrarse previamente ordenado de manera ascendente o descendente, y el algoritmo debe respetar ese mismo criterio**
- Todas las celdas deben contener valores positivos distintos de cero
- El vector no debe tener elementos repetidos o duplicados entre sus posiciones

---

**Pregunta 4: Cálculo Seguro del Punto Medio en Búsqueda Binaria**  
Al implementar la búsqueda binaria sobre un arreglo de gran tamaño con índices elevados, ¿por qué se prefiere calcular `medio = inicio + (fin - inicio) / 2` en lugar de `(inicio + fin) / 2`?
- Porque la división entre dos produce errores de redondeo en variables de punto flotante
- Porque la primera expresión se ejecuta en la mitad de ciclos de procesador gracias al compilador
- Porque la suma de dos índices de arreglo no está permitida como expresión entera en C++
- **Para prevenir un desbordamiento aritmético de enteros (*Integer Overflow*) si la suma `inicio + fin` excede el valor máximo representable por el tipo de dato**

---

**Pregunta 5: Mecánica de Ajuste de Punteros en Búsqueda Binaria**  
Buscamos el valor `clave = 70` en el arreglo ordenado `[10, 30, 50, 70, 90]` (`inicio = 0`, `fin = 4`). Si en la primera iteración el punto medio es `medio = 2` (`arr[2] == 50`), ¿cómo se actualizan los límites para la siguiente pasada?
- **`inicio = medio + 1;` (como `50 < 70`, el elemento solo puede estar en el subrango derecho)**
- `fin = medio - 1;` (descartando la mitad derecha)
- `inicio = medio;` (manteniendo la posición central como cota inferior)
- `medio = (inicio + fin) / 2;` sin alterar las variables `inicio` ni `fin`

---

**Pregunta 6: Condición de Parada de la Búsqueda Binaria**  
En una implementación de Búsqueda Binaria en C++ donde `inicio` y `fin` representan índices inclusivos en el rango de búsqueda, ¿cuál es la condición de control en el bucle `while` que garantiza que el subarreglo sigue siendo válido?
- `while (inicio < fin)`
- `while (arr[medio] != clave)`
- **`while (inicio <= fin)`**
- `while (inicio != 0)`

---

**Pregunta 7: Eficiencia Logarítmica de la Búsqueda Binaria (O(log n))**  
En una lista ordenada de 1.000.000 de elementos, ¿cuántas iteraciones o evaluaciones del elemento central necesitará aproximadamente la Búsqueda Binaria en el peor caso?
- Aproximadamente 500.000 evaluaciones lineales
- **Aproximadamente 20 evaluaciones del elemento central, ya que log₂(1.000.000) ≈ 19,93**
- 1.000.000 de evaluaciones directas
- Exactamente 2 evaluaciones fijas

---

**Pregunta 8: Principio Físico del Ordenamiento Burbuja (*Bubble Sort*)**  
Al ordenar ascendentemente mediante la variante de Burbuja que recorre el arreglo de izquierda a derecha comparando parejas adyacentes (`arr[j] > arr[j + 1]`), ¿qué ocurre con certeza matemática tras finalizar la **primera pasada completa**?
- El arreglo completo queda inmediatamente ordenado en su totalidad
- El elemento más pequeño de todos se coloca indefectiblemente en el índice `0`
- Se intercambian todas las posiciones pares del arreglo
- **El elemento más grande de todo el arreglo queda ubicado con certeza en la última posición válida (`tam - 1`)**

---

**Pregunta 9: Límite del Bucle Interno en el Método Burbuja**  
Observa el esqueleto clásico del algoritmo de la Burbuja:
```cpp
for (int i = 0; i < tam - 1; i++) {
    for (int j = 0; j < /* LIMITE */; j++) {
        if (arr[j] > arr[j + 1]) {
            intercambiar(arr[j], arr[j + 1]);
        }
    }
}
```
¿Cuál es la expresión óptima para `/* LIMITE */` que evita comparar innecesariamente los elementos que ya quedaron ordenados al fondo en pasadas anteriores?
- **`tam - 1 - i`**
- `tam`
- `tam - 1`
- `i + 1`

---

**Pregunta 10: Optimización con Bandera Booleana en Burbuja**  
Se aplica el método de la Burbuja sobre un vector que ya se encuentra completamente ordenado:
```cpp
[10, 20, 30, 40, 50]
```
El algoritmo utiliza la bandera booleana `huboIntercambio` y la siguiente condición:
```cpp
if (!huboIntercambio) {
    break;
}
```
¿Cuál es la complejidad temporal del algoritmo en este mejor caso?
- O(log n), porque divide el arreglo sucesivamente en mitades
- O(n²), porque siempre completa todas las pasadas independientemente del estado previo
- O(1), porque al no haber intercambios se asume que no requiere recorrer el arreglo
- **O(n), porque realiza una única pasada de verificación de n - 1 comparaciones y finaliza**

---

**Pregunta 11: Principio Fundamental de la Selección Directa (*Selection Sort*)**  
Al aplicar el método de Selección Directa (*Selection Sort*) para ordenar un arreglo de menor a mayor, ¿en qué consiste cada iteración `i` de este algoritmo?
- En comparar e intercambiar continuamente parejas adyacentes desordenadas
- En dividir el arreglo recursivamente por la mitad hasta alcanzar subvectores unitarios
- **En buscar el índice del menor elemento en la zona desordenada y realizar un único intercambio colocándolo en la posición `i`**
- En insertar el elemento `i` desplazando todos los elementos mayores previos hacia la derecha

---

**Pregunta 12: Ventaja de Selección Directa ante Costos Elevados de Escritura**  
En un dispositivo embebido cuya memoria no volátil (por ejemplo, Flash o EEPROM) tiene un ciclo limitado de escrituras antes de sufrir desgaste físico, ¿por qué Selección Directa es preferible a Burbuja?
- Porque Selección realiza menos comparaciones lógicas que Burbuja en el peor caso
- **Porque Selección realiza como máximo n - 1 intercambios de elementos, mientras que Burbuja puede realizar hasta n(n - 1)/2 intercambios en el peor caso (lo que reduce drásticamente las escrituras físicas en memoria)**
- Porque Selección no requiere el uso de variables auxiliares en memoria
- Porque Selección ejecuta su ordenamiento en tiempo asintótico logarítmico O(n log n)

---

**Pregunta 13: Analogía y Mecánica de la Inserción Directa (*Insertion Sort*)**  
Al utilizar la analogía clásica de ordenar naipes o cartas en la mano, ¿qué técnica refleja con exactitud el algoritmo de Inserción Directa (*Insertion Sort*)?
- **Tomar un elemento a la vez e insertarlo en su posición correcta dentro de la sección ya ordenada, desplazando hacia la derecha los elementos mayores**
- Buscar la carta de mayor valor en toda la mesa e intercambiarla directamente con la última posición
- Comparar sucesivamente cartas adyacentes de izquierda a derecha e intercambiarlas hasta que no existan inversiones
- Comparar simultáneamente los dos extremos de la baraja y avanzar progresivamente hacia el centro

---

**Pregunta 14: Comportamiento de Inserción Directa ante Arreglos Casi Ordenados**  
Si se aplica Inserción Directa sobre un arreglo de 10.000 elementos que contiene muy pocas inversiones y cuyos elementos fuera de posición están desplazados solo unas pocas posiciones:
```cpp
while (j >= 0 && arr[j] > clave) {
    arr[j + 1] = arr[j];
    j--;
}
```
¿Por qué Inserción Directa puede alcanzar un comportamiento cercano a O(n) en este escenario?
- Porque el compilador detecta la regularidad del arreglo y vectoriza el bucle para ejecutarlo en paralelo
- Porque Inserción Directa reduce asintóticamente sus comparaciones a O(log n) al detectar datos parcialmente ordenados
- Porque no necesita memoria auxiliar para almacenar la variable temporal `clave`
- **Porque la condición `arr[j] > clave` resulta falsa casi de inmediato en la mayoría de las iteraciones, por lo que se realizan muy pocos desplazamientos**

---

**Pregunta 15: Criterio de Ordenamiento Descendente (Mayor a Menor)**  
Se desea ordenar una lista de puntajes o valores numéricos de mayor a menor (orden descendente) utilizando el método de la Burbuja estándar. ¿Qué modificación puntual debe realizarse en la condición del algoritmo?
- Invertir el sentido del bucle externo para que su índice decrezca desde `tam - 1` hasta `0`
- **Cambiar la condición de comparación adyacente de `arr[j] > arr[j + 1]` a `arr[j] < arr[j + 1]`**
- Cambiar la condición de comparación adyacente de `arr[j] > arr[j + 1]` a `arr[j] >= arr[j + 1]`
- Recorrer el bucle interno en sentido inverso desde el final hacia el inicio sin modificar la condición de comparación

---

**Pregunta 16: Trazado de Código — Primera Pasada de Burbuja**  
Dado el arreglo desordenado `v = [5, 1, 4, 2, 8]`. Si se ejecuta **únicamente la primera pasada completa** del método de la Burbuja estándar (`i = 0`), ¿cuál es el estado exacto del arreglo resultante?
- **`[1, 4, 2, 5, 8]`**
- `[1, 2, 4, 5, 8]`
- `[5, 4, 2, 1, 8]`
- `[1, 5, 4, 2, 8]`

---

**Pregunta 17: Trazado de Código — Primera Pasada de Selección Directa**  
Dado el arreglo desordenado `v = [64, 25, 12, 22, 11]`. Si se ejecuta **únicamente la primera pasada completa** de Selección Directa (`i = 0`), ¿en qué estado queda el arreglo tras el intercambio?
- `[25, 64, 12, 22, 11]`
- `[11, 12, 22, 25, 64]`
- **`[11, 25, 12, 22, 64]` (intercambia el mínimo absoluto `11` con la posición inicial `64`)**
- `[12, 25, 64, 22, 11]`

---

**Pregunta 18: Trazado de Búsqueda Binaria — Detección de Inexistencia**  
Buscamos el valor `1985` en el vector cronológico ordenado `[1953, 1986, 2019, 2052]` mediante búsqueda binaria. Al finalizar todas las iteraciones del algoritmo sin encontrar el año, ¿qué valores tienen `inicio` y `fin`?
- `inicio = 0, fin = 4`
- `inicio = 1, fin = 1`
- `inicio = -1, fin = -1`
- **`inicio = 1, fin = 0` (la condición de cruce `inicio > fin` determina formalmente la inexistencia de la clave)**

---

**Pregunta 19: Cuadro Comparativo de Complejidad en el Peor Caso**  
Al clasificar los tres métodos elementales de ordenamiento (Burbuja, Selección e Inserción) según su complejidad temporal en el **peor de los casos** (por ejemplo, un arreglo ordenado en sentido inverso), ¿cuál de las siguientes afirmaciones es correcta?
- Burbuja O(n), Selección O(log n), Inserción O(n²)
- **Los tres métodos presentan una complejidad temporal cuadrática de O(n²) en el peor caso**
- Burbuja O(n²), Selección O(n), Inserción O(log n)
- Burbuja O(n log n), Selección O(n²), Inserción O(n)

---

**Pregunta 20: Arquitectura Integrada: Flujo de Carga, Ordenamiento y Consulta**  
En una aplicación se cargan primero todos los datos de un lote. Una vez finalizada la carga, esos datos serán consultados muchas veces y no se agregarán nuevos elementos durante las consultas. ¿Cuál es el orden lógico de las operaciones para optimizar las búsquedas mediante Búsqueda Binaria?
- 1. Aplicar Búsqueda Binaria → 2. Cargar el lote de datos → 3. Ordenar el arreglo mediante Selección
- 1. Cargar el lote de datos → 2. Realizar búsquedas binarias directas → 3. Ordenar el arreglo al finalizar las consultas
- **1. Cargar el lote de datos → 2. Ordenar el arreglo → 3. Realizar las consultas masivas mediante Búsqueda Binaria**
- 1. Ordenar el arreglo → 2. Cargar el lote de datos → 3. Realizar consultas secuenciales
