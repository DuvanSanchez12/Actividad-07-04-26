class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class BST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertar(self.raiz, valor)

    def _insertar(self, nodo, valor):
        if nodo is None: return Nodo(valor)
        if valor < nodo.valor:
            nodo.izquierda = self._insertar(nodo.izquierda, valor)
        elif valor > nodo.valor:
            nodo.derecha = self._insertar(nodo.derecha, valor)
        return nodo

    # a) Mínimo: El extremo izquierdo
    def minimo(self):
        if self.raiz is None: return None
        actual = self.raiz
        while actual.izquierda:
            actual = actual.izquierda
        return actual.valor

    # b) Máximo: El extremo derecho
    def maximo(self):
        if self.raiz is None: return None
        actual = self.raiz
        while actual.derecha:
            actual = actual.derecha
        return actual.valor

    # c) Top N: Recorrido InOrder Inverso (Derecha -> Raíz -> Izquierda)
    def top_n(self, n):
        resultado = []
        def reverse_inorder(nodo):
            if nodo and len(resultado) < n:
                # Primero vamos por los más grandes (derecha)
                reverse_inorder(nodo.derecha)
                
                # Procesamos la raíz si aún necesitamos elementos
                if len(resultado) < n:
                    resultado.append(nodo.valor)
                
                # Luego vamos por la izquierda
                reverse_inorder(nodo.izquierda)
        
        reverse_inorder(self.raiz)
        return resultado

# Prueba:
torneo = BST()
puntos = [3200, 4100, 1800, 5000, 2700, 3900, 4600]
for p in puntos:
    torneo.insertar(p)

print("Minimo:", torneo.minimo())    # Tiene que salir: 1800
print("Maximo:", torneo.maximo())    # Tiene que salir: 5000
print("Top 3:",  torneo.top_n(3))    # Tiene que salir: [5000, 4600, 4100]