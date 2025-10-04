import numpy as np


def numpy_operations():
    np.random.seed(42)  # Для воспроизводимости результатов
    A = np.random.randint(1, 11, size=(5, 5))
    B = np.random.randint(1, 11, size=(5, 5))

    print("Матрица A:")
    print(A)
    print("\nМатрица B:")
    print(B)

    elementwise_product = A * B
    print("\nПоэлементное произведение A и B:")
    print(elementwise_product)

    matrix_product = np.dot(A, B)
    print("\nМатричное произведение A и B:")
    print(matrix_product)

    det_A = np.linalg.det(A)
    print(f"\nОпределитель матрицы A: {det_A:.2f}")

    B_transposed = B.T
    print("\nТранспонированная матрица B:")
    print(B_transposed)

    try:
        A_inv = np.linalg.inv(A)
        print("\nОбратная матрица для A:")
        print(A_inv)
    except np.linalg.LinAlgError:
        print("\nМатрица A вырождена, обратной матрицы не существует")

    C = A.sum(axis=1).reshape(-1, 1)  # Вектор-столбец сумм строк матрицы A
    try:
        x = np.linalg.solve(A, C)
        print("\nРешение системы A*x = C:")
        print(x)

        check = np.dot(A, x)
        print("\nПроверка решения (A*x):")
        print(check)
        print("\nИсходный вектор C:")
        print(C)

    except np.linalg.LinAlgError:
        print("Система уравнений не имеет решения или матрица A вырождена")


numpy_operations()