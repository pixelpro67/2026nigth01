def main():
    try:
        filas1 = int(input("Número de filas de la primera matriz: "))
        cols1 = int(input("Número de columnas de la primera matriz: "))
        filas2 = int(input("Número de filas de la segunda matriz: "))
        cols2 = int(input("Número de columnas de la segunda matriz: "))
    except ValueError:
        print("Entrada no válida.")
        return

    if cols1 != filas2:
        print("Error: las matrices no se pueden multiplicar.")
        return

    print("Ingrese los datos de la primera matriz:")
    matriz1 = []
    for i in range(filas1):
        fila = []
        for j in range(cols1):
            valor = float(input(f"A[{i+1},{j+1}]: "))
            fila.append(valor)
        matriz1.append(fila)

    print("Ingrese los datos de la segunda matriz:")
    matriz2 = []
    for i in range(filas2):
        fila = []
        for j in range(cols2):
            valor = float(input(f"B[{i+1},{j+1}]: "))
            fila.append(valor)
        matriz2.append(fila)

    # multiplicación
    resultado = [[0] * cols2 for _ in range(filas1)]
    for i in range(filas1):
        for j in range(cols2):
            suma = 0
            for k in range(cols1):
                suma += matriz1[i][k] * matriz2[k][j]
            resultado[i][j] = suma

    print("Resultado de la multiplicación:")
    for fila in resultado:
        print(" ".join(str(x) for x in fila))


if __name__ == "__main__":
    main()