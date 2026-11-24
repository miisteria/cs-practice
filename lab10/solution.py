import numpy as np  # Подключаем NumPy


def make_table(rows, columns):
    numbers = np.arange(rows * columns)
    # Создаём нужное количество целых чисел, начиная с 0.

    table = numbers.reshape(rows, columns)
    # Располагаем числа в rows строк и columns столбцов.

    return table.tolist()
    # Превращаем массив в обычный список списков.


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    arr = np.asarray(matrix, dtype=float)
    # Превращаем входную таблицу в массив NumPy.

    result = arr[row_start:row_stop, column_start:column_stop]
    # Выбираем строки и столбцы. Правые границы не входят.

    return result.tolist()


def replace_rectangle(
    matrix, row_start, row_stop, column_start, column_stop, value
):
    arr = np.asarray(matrix, dtype=float).copy()
    # Создаём независимую копию для изменений.

    arr[row_start:row_stop, column_start:column_stop] = value
    # Заполняем выбранный прямоугольник значением value.

    return arr.tolist()
    # Возвращаем всю изменённую таблицу.


def matrix_vector_product(matrix, vector):
    arr = np.asarray(matrix, dtype=float)
    # Превращаем матрицу в массив NumPy.

    vec = np.asarray(vector, dtype=float)
    # Превращаем вектор в массив NumPy.

    result = arr @ vec
    # @ выполняет матричное умножение.

    return result.tolist()
def matrix_multiply(left, right):
    left_arr = np.asarray(left, dtype=float)
    # Первая матрица.

    right_arr = np.asarray(right, dtype=float)
    # Вторая матрица.

    result = left_arr @ right_arr
    # Матричное произведение двух матриц.

    return result.tolist()


def transpose_matrix(matrix):
    arr = np.asarray(matrix, dtype=float)

    result = arr.T
    # Транспонируем: строки становятся столбцами.

    return result.tolist()


def solve_system(matrix, vector):
    arr = np.asarray(matrix, dtype=float)
    # Матрица коэффициентов системы.

    vec = np.asarray(vector, dtype=float)
    # Правая часть системы.

    result = np.linalg.solve(arr, vec)
    # Находим x, для которого arr @ x = vec.

    return np.round(result, 6).tolist()
    # По условию округляем решение до 6 знаков.


def tensor_channel_mean(tensor):
    arr = np.asarray(tensor, dtype=float)
    # Превращаем вложенные списки в многомерный массив.

    result = arr.mean(axis=-1)
    # Вычисляем среднее по последней оси.

    return result.tolist()


def point_distance(first, second):
    first_arr = np.asarray(first, dtype=float)
    # Координаты первой точки.

    second_arr = np.asarray(second, dtype=float)
    # Координаты второй точки.

    difference = first_arr - second_arr
    # Находим разницу координат.

    distance = np.linalg.norm(difference)
    # Вычисляем длину полученного вектора — расстояние между точками.

    return round(float(distance), 6)
    # Возвращаем обычное число, округлённое до 6 знаков.