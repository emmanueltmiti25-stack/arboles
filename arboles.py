from collections import deque

# Definición de la estructura del nodo
class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None
        self.derecho = None

# INSERCIÓN EN ÁRBOL BINARIO DE BÚSQUEDA (ABB)
# Qué hace: Coloca valores menores a la izquierda y mayores a la derecha.
def insertar(nodo, valor):
    if nodo is None:
        return Nodo(valor)
    if valor < nodo.valor:
        nodo.izquierdo = insertar(nodo.izquierdo, valor)
    elif valor > nodo.valor:
        nodo.derecho = insertar(nodo.derecho, valor)
    return nodo

# 1. RECORRIDO EN PREORDEN (Raíz -> Izquierdo -> Derecho)
# Resultado esperado: 50 30 20 40 70 60 80
def preorden(nodo):
    if nodo is not None:
        print(nodo.valor, end=" ")
        preorden(nodo.izquierdo)
        preorden(nodo.derecho)

# 2. RECORRIDO EN INORDEN (Izquierdo -> Raíz -> Derecho)
# Resultado esperado: 20 30 40 50 60 70 80 (siempre devuelve los datos ordenados en un ABB)
def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierdo)
        print(nodo.valor, end=" ")
        inorden(nodo.derecho)

# 3. RECORRIDO EN POSTORDEN (Izquierdo -> Derecho -> Raíz)
# Resultado esperado: 20 40 30 60 80 70 50
def postorden(nodo):
    if nodo is not None:
        postorden(nodo.izquierdo)
        postorden(nodo.derecho)
        print(nodo.valor, end=" ")

# 4. RECORRIDO POR NIVELES (Amplitud)
# Resultado esperado: 50 30 70 20 40 60 80
def por_niveles(raiz):
    if raiz is None:
        return
    cola = deque([raiz])
    while cola:
        nodo = cola.popleft()
        print(nodo.valor, end=" ")
        if nodo.izquierdo is not None:
            cola.append(nodo.izquierdo)
        if nodo.derecho is not None:
            cola.append(nodo.derecho)

# 5. BÚSQUEDA EN ABB
# Qué hace: Devuelve True si el valor existe en el árbol, False si no existe.
# Resultado esperado: Buscar 60 -> True | Buscar 90 -> False
def buscar(nodo, valor):
    if nodo is None:
        return False
    if nodo.valor == valor:
        return True
    elif valor < nodo.valor:
        return buscar(nodo.izquierdo, valor)
    else:
        return buscar(nodo.derecho, valor)

# 6. ELIMINACIÓN EN ABB
# Qué hace: Elimina un nodo manteniendo la propiedad de orden del árbol.
# Resultado esperado al eliminar 20 (Inorden): 30 40 50 60 70 80
def eliminar(nodo, valor):
    if nodo is None:
        return nodo

    if valor < nodo.valor:
        nodo.izquierdo = eliminar(nodo.izquierdo, valor)
    elif valor > nodo.valor:
        nodo.derecho = eliminar(nodo.derecho, valor)
    else:
        # Caso 1 y 2: Nodo sin hijos o con un solo hijo
        if nodo.izquierdo is None:
            return nodo.derecho
        elif nodo.derecho is None:
            return nodo.izquierdo

        # Caso 3: Nodo con dos hijos (se busca el sucesor inorden)
        temp = nodo.derecho
        while temp.izquierdo is not None:
            temp = temp.izquierdo
        nodo.valor = temp.valor
        nodo.derecho = eliminar(nodo.derecho, temp.valor)

    return nodo

if __name__ == "__main__":

    raiz = None
    valores = [50, 30, 20, 40, 70, 60, 80]
    for v in valores:
        raiz = insertar(raiz, v)

    print("Preorden:", end=" ")
    preorden(raiz)
    print()

    print("Inorden:", end=" ")
    inorden(raiz)
    print()

    print("Postorden:", end=" ")
    postorden(raiz)
    print()

    print("Por niveles:", end=" ")
    por_niveles(raiz)
    print()

    print(f"Buscar 60: {buscar(raiz, 60)} Buscar 90: {buscar(raiz, 90)}")

    raiz = eliminar(raiz, 20)
    print("Inorden después de eliminar 20:", end=" ")
    inorden(raiz)
    print()