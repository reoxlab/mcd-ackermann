import json
from time import perf_counter_ns
from statistics import median


def mcd(a, b, restos):
    """Devuelve el máximo común divisor de dos naturales y agrega cada resto a la lista recibida, incluido el cero final."""
    if b == 0:
        return a
    restos.append(a % b)
    return mcd(b, a % b, restos)


def ack(m, n, cuenta, pila=None, nivel=1):
    """Devuelve A(m,n) para naturales pequeños. Incrementa cuenta[0] incluso en la raíz y registra en pila la profundidad opcional."""
    cuenta[0] += 1
    if pila is not None:
        pila.append(nivel)
    if m == 0:
        return n + 1
    if n == 0:
        return ack(m - 1, 1, cuenta, pila, nivel + 1)
    interior = ack(m, n - 1, cuenta, pila, nivel + 1)
    return ack(m - 1, interior, cuenta, pila, nivel + 1)


def medir():
    """Sin parámetros, devuelve resultados y tiempos en ns de 31 corridas con contador y sin registrar la pila."""
    e, a = [], []
    for x, y in [(1071, 462), (48, 18), (270, 192)]:
        r = []
        e.append([x, y, mcd(x, y, r), r])
    for m, n in [(2, 3), (3, 3), (3, 4)]:
        tiempos = []
        for _ in range(31):
            c = [0]
            inicio = perf_counter_ns()
            valor = ack(m, n, c)
            tiempos.append(perf_counter_ns() - inicio)
        a.append([m, n, valor, c[0], median(tiempos), tiempos])
    return dict(e=e, a=a)


if __name__ == '__main__':
    print(json.dumps(medir(), indent=2))
