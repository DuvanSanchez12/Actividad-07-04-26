from collections import deque

metro = {
    "Portal Norte":   ["Toberin"],
    "Toberin":        ["Portal Norte", "Calle 142"],
    "Calle 142":      ["Toberin", "Calle 127"],
    "Calle 127":      ["Calle 142", "Pepe Sierra", "Alcala"],
    "Pepe Sierra":    ["Calle 127", "Niza"],
    "Alcala":         ["Calle 127", "Calle 100"],
    "Niza":           ["Pepe Sierra", "Calle 100"],
    "Calle 100":      ["Alcala", "Niza", "Virrey"],
    "Virrey":         ["Calle 100", "Centro"],
    "Centro":         ["Virrey", "Portal Sur"],
    "Portal Sur":     ["Centro"],
}

def ruta_minima(grafo, origen, destino):
    # Si el origen es igual al destino
    if origen == destino:
        return [origen]
    
    # Cola para BFS: guarda caminos (listas) en lugar de nodos individuales
    cola = deque([[origen]])
    visitados = {origen}

    while cola:
        # Sacamos el primer camino de la cola
        camino_actual = cola.popleft()
        # El nodo actual es el último elemento del camino
        nodo_actual = camino_actual[-1]

        # Explorar vecinos
        for vecino in grafo.get(nodo_actual, []):
            if vecino == destino:
                return camino_actual + [vecino]
            
            if vecino not in visitados:
                visitados.add(vecino)
                # Creamos un nuevo camino extendido y lo metemos a la cola
                nuevo_camino = list(camino_actual)
                nuevo_camino.append(vecino)
                cola.append(nuevo_camino)

    return None # Si no hay conexión

# Prueba:
print("Ruta mas corta:", ruta_minima(metro, "Portal Norte", "Centro"))