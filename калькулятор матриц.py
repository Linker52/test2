def generate_matrix(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            # Просим пользователя ввести каждый элемент
            value = int(input(f"Элемент [{i}][{j}]: "))
            row.append(value)
        matrix.append(row)
    return matrix

def add_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j] + matrix2[i][j])
        result.append(row)
    return result

def multiply_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix2[0])):
            sum_val = 0
            for k in range(len(matrix2)):
                sum_val += matrix1[i][k] * matrix2[k][j]
            row.append(sum_val)
        result.append(row)
    return result

def transpose_matrix(matrix):
    result = []
    for j in range(len(matrix[0])):
        row = []
        for i in range(len(matrix)):
            row.append(matrix[i][j])
        result.append(row)
    return result

def display_matrix(matrix):
    for row in matrix:
        print(row)

print("Калькулятор матриц")
print("Доступные операции: +, *, Т")

operation = input("Введите операцию: ")

if operation == '+':
    rows = int(input("Количество строк: "))
    cols = int(input("Количество столбцов: "))
    
    print("Матрица 1:")
    matrix1 = generate_matrix(rows, cols)
    print("Матрица 2:")
    matrix2 = generate_matrix(rows, cols)
    
    result = add_matrices(matrix1, matrix2)
    
    print("Матрица 1:")
    display_matrix(matrix1)
    print("Матрица 2:")
    display_matrix(matrix2)
    print("Результат сложения:")
    display_matrix(result)

elif operation == '*':
    rows1 = int(input("Количество строк первой матрицы: "))
    cols1 = int(input("Количество столбцов первой матрицы: "))
    rows2 = int(input("Количество строк второй матрицы: "))
    cols2 = int(input("Количество столбцов второй матрицы: "))
    
    print("Матрица 1:")
    matrix1 = generate_matrix(rows1, cols1)
    print("Матрица 2:")
    matrix2 = generate_matrix(rows2, cols2)
    
    result = multiply_matrices(matrix1, matrix2)
    
    print("Матрица 1:")
    display_matrix(matrix1)
    print("Матрица 2:")
    display_matrix(matrix2)
    print("Результат умножения:")
    display_matrix(result)

elif operation.upper() == 'Т':
    rows = int(input("Количество строк: "))
    cols = int(input("Количество столбцов: "))
    
    print("Исходная матрица:")
    matrix = generate_matrix(rows, cols)
    result = transpose_matrix(matrix)
    
    print("Исходная матрица:")
    display_matrix(matrix)
    print("Транспонированная матрица:")
    display_matrix(result)

else:
    print("Неверная операция")