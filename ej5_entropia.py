from math import log2

from numpy import var


class ConjuntoEntrenamiento:
    """Conjunto de ejemplos identificados por número. Positivos y negativos se
    numeran por separado: si dos conjuntos usan el mismo número en la misma clase,
    comparten ese ejemplo."""

    def __init__(self, pos=(), neg=()):
        self.pos = set(pos)
        self.neg = set(neg)

    def __len__(self):
        return len(self.pos) + len(self.neg)

    def __or__(self, otro):
        """D1 | D2: unión (los ejemplos compartidos cuentan una sola vez)."""
        return ConjuntoEntrenamiento(self.pos | otro.pos, self.neg | otro.neg)

    def __and__(self, otro):
        """D1 & D2: ejemplos compartidos."""
        return ConjuntoEntrenamiento(self.pos & otro.pos, self.neg & otro.neg)

    def __repr__(self):
        return f"[{len(self.pos)}+, {len(self.neg)}-]"

    def entropia(self):
        """Entropía del conjunto (fórmula del tema 4)."""
        n = len(self)
        return -sum(k / n * log2(k / n) for k in (len(self.pos), len(self.neg)) if k > 0)

    def ProporsionPositivos(self):
        """Proporción de ejemplos positivos en el conjunto."""
        return len(self.pos) / len(self) if len(self) > 0 else 0

    def ReprepAsH(self):
        return f"H({self.ProporsionPositivos():.2f})"


def comprobar(nombre, D1, D2):
    """Comprueba (Ent(D1) + Ent(D2)) / 2 <= Ent(D1 u D2)."""
    U = D1 | D2
    izq = (D1.entropia() + D2.entropia()) / 2
    der = U.entropia()
    print(f"{nombre}")
    print(f"  D1={D1}  D2={D2}  compartidos={len(D1 & D2)}  D1uD2={U}")
    print(f"  (a) izquierda = {izq:.4f}   derecha = {der:.4f}   ¿se cumple? {izq <= der}")


def comprobar_b(D1, D2):
    """Comprueba Ent(D1 u D2) < Ent(D1) + Ent(D2), solo si D1 y D2 comparten ejemplos."""
    if len(D1 & D2) == 0:
        print("  (b) no aplica: D1 y D2 no comparten ningún ejemplo\n")
        return
    izq = (D1 | D2).entropia()
    der = D1.entropia() + D2.entropia()
    print(f"  (b) izquierda = {izq:.4f}   derecha = {der:.4f}   ¿se cumple? {izq < der}\n")


# Caso 1: no comparten ningún ejemplo (identificadores distintos)
D1 = ConjuntoEntrenamiento(pos=range(0, 2), neg=range(0, 2))
D2 = ConjuntoEntrenamiento(pos=range(10, 30), neg=range(5, 6))
comprobar("Caso 1: disjuntos", D1, D2)
comprobar_b(D1, D2)

# Caso 2: d1 es subcojunto de d2
D1 = ConjuntoEntrenamiento(pos=range(0, 5), neg=range(0, 5))
D2 = ConjuntoEntrenamiento(pos=range(0, 10), neg=range(0, 5))
comprobar("Caso 2: d1 es subcojunto de d2", D1, D2)
comprobar_b(D1, D2)

# Caso 3: d1 y d2 comparten algunos ejemplos, pero no todos
D1 = ConjuntoEntrenamiento(pos=range(0, 1), neg=range(0, 20))
D2 = ConjuntoEntrenamiento(pos=range(0, 20), neg=range(0, 1))
comprobar("Caso 3: d1 y d2 comparten algunos ejemplos", D1, D2)
comprobar_b(D1, D2)

# Caso 4: son iguales
D1 = ConjuntoEntrenamiento(pos=range(0, 100), neg=range(0, 3))
D2 = ConjuntoEntrenamiento(D1.pos, D1.neg)
comprobar("Caso 4: iguales", D1, D2)
comprobar_b(D1, D2)


# ejercicio 1
conjunto02 = ConjuntoEntrenamiento(pos=range(1), neg=range(4))
print(f"{conjunto02.ReprepAsH()} = {conjunto02.entropia():.4f}")

conjunto08 = ConjuntoEntrenamiento(pos=range(4), neg=range(1))
print(f"{conjunto08.ReprepAsH()} = {conjunto08.entropia():.4f}")

conjunto05 = ConjuntoEntrenamiento(pos=range(2), neg=range(2))
print(f"{conjunto05.ReprepAsH()} = {conjunto05.entropia():.4f}")

mediadelasH = (conjunto02.entropia() + conjunto08.entropia()) / 2

print(f"media de las entropías de los conjuntos 0.2 y 0.8 = {mediadelasH:.4f}")
print(f"entropía del conjunto 0.5 = {conjunto05.entropia():.4f}")
# mediadelasH < conjunto05.entropia()  # True
print(f"¿se cumple que la media de las entropías de los conjuntos 0.2 y 0.8 es menor que la entropía del conjunto 0.5? {mediadelasH < conjunto05.entropia()}")