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

variables.remove("X")
variables.append("X")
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

def eliminacao_gaussiana(n, m, matriz):
    colunas_pivos = []
    linha_a_receber_pivo = 0
    
    for j in range(n - 1):

        if linha_a_receber_pivo >= m:
            break

        linha_do_maior_pivo = linha_a_receber_pivo
        for idx in range(linha_a_receber_pivo, m):
            if abs(matriz[idx][j]) > abs(matriz[linha_do_maior_pivo][j]):
                linha_do_maior_pivo = idx

        if matriz[linha_do_maior_pivo][j] == 0:
            continue

        matriz[linha_a_receber_pivo], matriz[linha_do_maior_pivo] = matriz[linha_do_maior_pivo], matriz[linha_a_receber_pivo]

        for i in range(linha_a_receber_pivo + 1, m):
            multiplicador = matriz[i][j] / matriz[linha_a_receber_pivo][j]

            for k in range(j, n):
                matriz[i][k] -= multiplicador * matriz[linha_a_receber_pivo][k]

        colunas_pivos.append(j)
        linha_a_receber_pivo += 1

    return matriz, colunas_pivos

def resolve_triangular(n, m, matriz, colunas_pivos):
    x = [0.0 for _ in range(n)]

    for i in range(m):
        if all([matriz[i][j] == 0 for j in range(n)]) and matriz[i][n - 1] != 0:    
            print("incompativel")
            return None

    # Retro-substituição
    for i in range(len(colunas_pivos) - 1, -1, -1):
        somatorio = 0

        for j in range(colunas_pivos[i] + 1, n):
            somatorio += matriz[i][j] * x[j]

        x[colunas_pivos[i]] = (matriz[i][n-1] - somatorio) / matriz[i][colunas_pivos[i]]

    return x

matriz_x, pivos_x = eliminacao_gaussiana(equation_len, len(x_coordinates), x_coordinates)
solucoes_x = resolve_triangular(equation_len, len(x_coordinates), matriz_x, pivos_x)

matriz_y, pivos_y = eliminacao_gaussiana(equation_len, len(y_coordinates), y_coordinates)
solucoes_y = resolve_triangular(equation_len, len(y_coordinates), matriz_y, pivos_y)

print(solucoes_x)
print(solucoes_y)
print(solucoes_x[-2], solucoes_y[-2])