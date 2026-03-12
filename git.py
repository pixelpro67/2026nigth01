import sys
import numpy as np

def read_matrix(name):
    """Lee una matriz de la entrada estándar.
    El usuario proporciona número de filas y columnas
    y luego cada fila en una línea separada.
    """
    try:
        r = int(input(f"{name}: número de filas: ").strip())
        c = int(input(f"{name}: número de columnas: ").strip())
    except ValueError:
        raise ValueError("filas y columnas deben ser enteros")
    mat = []
    for i in range(r):
        linea = input(f"{name} fila {i+1} (valores separados por espacios): ").strip()
        partes = linea.split()
        if len(partes) != c:
            raise ValueError(f"se esperaban {c} valores en la fila, obtuvo {len(partes)}")
        mat.append([float(x) for x in partes])
    return mat

def divide_matrices(a, b):
    """Realiza la división element‑wise de dos matrices."""
    A = np.array(a, dtype=float)
    B = np.array(b, dtype=float)
    if A.shape != B.shape:
        raise ValueError("las matrices deben tener la misma forma")
    if np.any(B == 0):
        raise ZeroDivisionError("división por cero en la matriz")
    return A / B

def main():
    try:
        A = read_matrix("Matriz A")
        B = read_matrix("Matriz B")
    except Exception as e:
        print("error leyendo matrices:", e, file=sys.stderr)
        sys.exit(1)

    try:
        C = divide_matrices(A, B)
    except Exception as e:
        print("error al dividir:", e, file=sys.stderr)
        sys.exit(1)

    print("A =")
    for fila in A:
        print("  ", fila)
    print("B =")
    for fila in B:
        print("  ", fila)
    print("A / B =")
    for fila in C:
        print("  ", fila)

if __name__ == "__main__":
    main()