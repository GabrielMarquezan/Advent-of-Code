with open("input.txt", "r") as fp:
    lines = fp.read().split("\n")

coordinates = {}
variables = []
x_coordinates = []
y_coordinates = []

for line in lines:
    parts = line.split()
    if parts[0] not in variables:
        variables.append(parts[0])

    if "from" in line:
        if parts[-1] not in variables:
            variables.append(parts[-1])
    elif "between" in line:
        if parts[3] not in variables:
            variables.append(parts[3])

        if parts[5] not in variables:
            variables.append(parts[5])

variables.append("result")

equation_len = len(variables)

for line in lines:
    new_x_eq = [0 for _ in range(equation_len)]
    new_y_eq = [0 for _ in range(equation_len)]
    parts = line.split()
    main_idx = variables.index(parts[0])
    if "is at" in line:
        x, y = parts[-1].split(",", 1)
        new_x_eq[main_idx] = 1
        new_x_eq[-1] = int(x)
        new_y_eq[main_idx] = 1
        new_y_eq[-1] = int(y)
    elif "from" in line:
        x, y = parts[2].split(",", 1)
        ref = parts[-1]
        ref_idx = variables.index(ref)
        new_x_eq[main_idx] = 1
        new_x_eq[ref_idx] = -1
        new_x_eq[-1] = int(x)
        new_y_eq[main_idx] = 1
        new_y_eq[ref_idx] = -1
        new_y_eq[-1] = int(y)
    elif "between" in line:
        ref1 = parts[3]
        ref1_idx = variables.index(ref1)
        ref2 = parts[5]
        ref2_idx = variables.index(ref2)
        new_x_eq[main_idx] = 2
        new_x_eq[ref1_idx] = -1
        new_x_eq[ref2_idx] = -1
        new_x_eq[-1] = 0
        new_y_eq[main_idx] = 2
        new_y_eq[ref1_idx] = -1
        new_y_eq[ref2_idx] = -1
        new_y_eq[-1] = 0

    x_coordinates.append(new_x_eq)
    y_coordinates.append(new_y_eq)

print(equation_len)
print(len(x_coordinates))

def troca_linhas(n, matriz, linha_um, linha_dois, coluna_pivo):
    if linha_um == linha_dois:
        for i in range(linha_um + 1, n):
            if matriz[i][coluna_pivo] != 0:
                aux = matriz[i]
                matriz[i] = matriz[linha_um]
                matriz[linha_um] = aux
                return True
    else:
        aux = matriz[linha_dois]
        matriz[linha_um] = matriz[linha_dois]
        matriz[linha_dois] = aux
        return True

    return False


def subtrai_linhas(m, matriz, multiplicador, i, j, coluna_pivo):
    for jj in range(coluna_pivo, m):
        matriz[i][jj] -= multiplicador * matriz[j][jj]


def eliminacao_gaussiana(n, m, matriz):
    for i in range(n - 1):
        for j in range(m):
            if matriz[i][j] == 0:
                if not troca_linhas(n, matriz, i, i, j):
                    break

            for k in range(i + 1, n):
                multiplicador = matriz[k][j] / matriz[i][j]
                subtrai_linhas(n + 1, matriz, multiplicador, k, j)

    return matriz

eliminacao_gaussiana(equation_len - 1, x_coordinates)
eliminacao_gaussiana(equation_len - 1, y_coordinates)

x_idx = variables.index("X")
for i in range(equation_len - 1):
    if x_coordinates[x_idx] != 0:
        print(x_coordinates[-1], y_coordinates[-1])