#include "sistemas_lineares.h"


// Implementei isso aqui em método numéricos computacionais e reaproveitei

int main()
{
    double** normal = matriz_dinamica(3, 3);
    normal[0][0] = 10; normal[0][1] = 2; normal[0][2] = 1;
    normal[1][0] = 5; normal[1][1] = 1; normal[1][2] = 4; 
    normal[2][0] = 2; normal[2][1] = 3; normal[2][2] = 10;
    double* b = malloc(3 * sizeof(double));
    b[0] = 13;
    b[1] = 10;
    b[2] = 15;
    double** ampliada = cria_ampliada(3, normal, b);

    printf("--- Método de Gauss-Jacobi ---\n");
    iterativo_de_gauss_jacobi(3, normal, b, 0.000001, 100000);

    printf("\n--- Método de Gauss-Seidel ---\n");
    iterativo_de_gauss_seidel(3, normal, b, 0.000001, 100000);

    printf("\n--- Método de Eliminação Gaussiana ---\n");
    LU lu;
    lu = eliminacao_gaussiana(3, ampliada);
    double* solucao = resolve_triangular(3, 4, ampliada, true);

    printf("Solução exata:\n");
    for(int i = 0; i < 3; i++) printf("   x%d: %lf\n", i+1, solucao[i]);

    printf("\n--- Fatoração LU ---\n");
    
    printf("MATRIZ U:");
    imprime_matriz(3, 3, lu.matriz_U);
    printf("\nMATRIZ L:");
    imprime_matriz(3, 3, lu.matriz_L);
    printf("\nMATRIZ P:");
    imprime_matriz(3, 3, lu.matriz_P);

    for(int k = 0; k < 3; k++)
    {
        free(ampliada[k]);
        free(normal[k]);
        free(lu.matriz_L[k]);
        free(lu.matriz_U[k]);
        free(lu.matriz_P[k]);
    }

    free(ampliada);
    free(normal);
    free(lu.matriz_L);
    free(lu.matriz_P);
    free(lu.matriz_U);
    free(solucao);

    return 0;
}

////////////////////////////////////////////////////////////////////////
//                       FUNÇÕES AUXILIARES                           //
////////////////////////////////////////////////////////////////////////

// Junta matriz A com o vetor b
double** cria_ampliada(int n, double** matriz, double* vetor)
{
    double** ampliada = matriz_dinamica(n, n + 1);
    for(int i = 0; i < n; i++)
    {
        for(int j = 0; j <= n; j++)
        {
            if(j != n) ampliada[i][j] = matriz[i][j];
            else ampliada[i][j] = vetor[i];
        }
    }

    return ampliada;
}

// Realiza a operação Li = Li - Mij * Lj
void subtrai_linhas(int m, double** matriz, double multiplicador, int i, int j)
{
    for(int jj = 0; jj < m; jj++) matriz[i][jj] = matriz[i][jj] - multiplicador * matriz[j][jj];
}

// Realiza a troca de linhas da Eliminação Gaussiana
int troca_linhas(int n, int m, double** matriz, int linha_um, int linha_dois)
{
    if(linha_um == linha_dois)
    {
        for(int i = linha_um + 1; i < n; i++)
        {
            if(matriz[i][linha_um] != 0)
            {
                double* aux = matriz[linha_um];
                matriz[linha_um] = matriz[i];
                matriz[i] = aux;
                return i;
            }
        }
    }
    else
    {
        double* aux = matriz[linha_um];
        matriz[linha_um] = matriz[linha_dois];
        matriz[linha_dois] = aux;
        return linha_dois;
    }
    return NAN;
}

// Simplesmente aloca uma matriz NxM dinamicamente
double** matriz_dinamica(int n, int m)
{
    double** matriz = malloc(n * sizeof(double*));
    if(matriz == NULL) return NULL;
    for(int i = 0; i < n; i++)
    {
        matriz[i] = malloc(m * sizeof(double));
        if(matriz[i] == NULL)
        {
            for(int j = 0; j < i; j++) free(matriz[j]);
            free(matriz);
            return NULL;
        }
    }
    
    return matriz;
}

void libera_matriz(int n, double** matriz)
{
    for(int i = 0; i < n; i++) free(matriz[i]);
    free(matriz);
}

void preenche_matriz_com_zero(int n, double** matriz)
{
    for(int i = 0; i < n; i++)
    {
        for(int j = 0; j < n; j++) matriz[i][j] = 0;
    }
}

void preenche_diagonal_com_um(int n, double** matriz)
{
    for(int i = 0; i < n; i++) matriz[i][i] = 1;
}

// Auxilia na Fatoração LU
void inicializa_matriz_identidade(int n, double** matriz)
{
    preenche_matriz_com_zero(n, matriz);
    preenche_diagonal_com_um(n, matriz);
}

void soma_vetores(int n, double* vetor_x, double* vetor_y, double* resultado)
{
    for(int i = 0; i < n; i++) resultado[i] = vetor_x[i] + vetor_y[i];
}

void multiplicacao_de_matriz_por_vetor(int n, double** matriz, double* vetor, double* resultado)
{
    for(int i = 0; i < n; i++)
    {
        resultado[i] = 0;
        for(int j = 0; j < n; j++) resultado[i] += matriz[i][j] * vetor[j];
    }
}

double** multiplicacao_de_matrizes(int n, double** matriz_a, double** matriz_b)
{
    double** resultado = matriz_dinamica(n, n);
    for(int i = 0; i < n; i++)
    {
        for(int j = 0; j < n; j++)
        {
            double somatorio = 0;
            for(int k = 0; k < n; k++) somatorio += matriz_a[i][k] * matriz_b[k][j];
            resultado[i][j] = somatorio;
        }
    }

    return resultado;
}

void imprime_matriz(int n, int m, double** matriz)
{
    for(int i = 0; i < n; i++)
    {
        printf("\n");
        for(int j = 0; j < m; j++) printf("%.3lf ", matriz[i][j]);
    }

    printf("\n");
}

// Calcula a norma infinita para os métodos iterativos
double norma_infinita(int n, double* x)
{
    double norma = 0;
    for(int i = 0; i < n; i++)
    {
        double xi = fabs(x[i]);
        if(xi > norma) norma = xi; // Muda a norma para o maior valor
    }
    return norma;
}

// Calcula o erro para os métodos iterativos
double calcula_erro(int n, double* x_novo, double* x_antigo)
{
    double vetor_diferenca[n];
    for(int i = 0; i < n; i++) vetor_diferenca[i] = x_novo[i] - x_antigo[i];

    double norma_x_novo = norma_infinita(n, x_novo);
    if(fabs(norma_x_novo) < 0.00000001) return norma_infinita(n, vetor_diferenca);

    return norma_infinita(n, vetor_diferenca) / norma_x_novo;
}

////////////////////////////////////////////////////////////////////////
//                              MÉTODOS                               //
////////////////////////////////////////////////////////////////////////

double* resolve_triangular(int n, int m, double** ampliada, bool isSuperior)
{
    double* vetor_x = malloc(n * sizeof(double));
    if(vetor_x == NULL)
    {
        free(vetor_x);
        return NULL;
    }

    if(isSuperior)
    {
        // Calcula o valor de Xn
        vetor_x[n - 1] = ampliada[n - 1][m - 1] / ampliada[n - 1][n - 1];
        for(int i = n - 2; i >= 0; i--) // Realiza a retro-substituição
        {
            double somatorio = 0;
            for(int j = i + 1; j < n; j++) somatorio += ampliada[i][j] * vetor_x[j];
            vetor_x[i] = (ampliada[i][m - 1] - somatorio) / ampliada[i][i];
        }
    }
    else // Se for triangular inferior
    {
        // Calcula o valor de X1
        vetor_x[0] = ampliada[0][m - 1] / ampliada[0][0];
        for(int i = 1; i < n; i++) // Realiza a substituição
        {
            double somatorio = 0;
            for (int j = 0; j < i; j++) somatorio += ampliada[i][j] * vetor_x[j];
            vetor_x[i] = (ampliada[i][m - 1] - somatorio) / ampliada[i][i];
        }
    }

    return vetor_x;
}

LU eliminacao_gaussiana(int n, double** matriz)
{
    double multiplicador = 0;
    double** matriz_l = matriz_dinamica(n, n);
    double** matriz_p = matriz_dinamica(n, n);
    double** aux = matriz_dinamica(n, n);
    double** matriz_u = matriz_dinamica(n, n);

    //Inicializa matrizes L e de Permutação
    preenche_matriz_com_zero(n, matriz_l);
    inicializa_matriz_identidade(n, matriz_p);

    for(int j = 0; j < n - 1; j++)
    {
        if(matriz[j][j] == 0) // Troca linhas se o pivô for zero
        {
            int linha_trocada = troca_linhas(n, n + 1, matriz, j, j);
            if(linha_trocada == NAN)
            {
                printf("Não foi possível realizar troca de linhas. Sistema sem solução única ou incompatível\n");
                for(int k=0; k < n; k++) 
                {
                    free(matriz_l[k]);
                    free(matriz_p[k]);
                    free(matriz_u[k]);
                }
                free(matriz_l);
                free(matriz_p);
                free(matriz_u);
                exit(1);
            }

            linha_trocada = troca_linhas(n, n, matriz_p, j, linha_trocada);
            if(linha_trocada == NAN) printf("\nNÃO DEU PRA TROCAR A MATRIZ P\n");
        }

        for(int i = j + 1; i < n; i++) // Calcula multiplicador e a matriz L de multiplicadores
        {
            multiplicador = matriz[i][j] / matriz[j][j];
            matriz_l[i][j] = multiplicador;
            subtrai_linhas(n + 1, matriz, multiplicador, i, j); // Li = Li - Mij * Lj 
            aux = matriz_l;
            matriz_l = multiplicacao_de_matrizes(n, matriz_l, matriz_p);
            libera_matriz(n, aux);
        }
    }

    preenche_diagonal_com_um(n, matriz_l);

    // Copia a matriz sem o vetor b para matriz_u
    for(int i = 0; i < n; i++)
    {
        for(int j = 0; j < n; j++) matriz_u[i][j] = matriz[i][j];
    }

    LU lu = {matriz_l, matriz_u, matriz_p};

    return lu;
}

void iterativo_de_gauss_jacobi(int n, double** matriz_a, double* vetor_b, double epsilon, int max_iter)
{
    // Aloca as estruturas necessárias para Xk+1 = C * Xk + g
    // Inicializa um erro arbitrariamente grande para iniciar o laço principal
    double erro = 10000000;
    double** matriz_c = matriz_dinamica(n, n);
    double* vetor_g = malloc(n * sizeof(double));
    double* x_antigo = malloc(n * sizeof(double));
    double* x_novo = malloc(n * sizeof(double));
    double* aux = malloc(n * sizeof(double));

    for(int i = 0; i < n; i++) // Monta matriz C e vetor g
    {
        x_antigo[i] = 0; // inicializa com o valor zero para não dar problema no somatório depois
        vetor_g[i] = vetor_b[i] / matriz_a[i][i];
        for(int j = 0; j < n; j++)
        {
            if(i != j) matriz_c[i][j] = -matriz_a[i][j] / matriz_a[i][i];
            else matriz_c[i][j] = 0;
        }
    }
    
    int i = 0; 
    while(i < max_iter && erro > epsilon)
    {
        // Realiza C * Xk e insere resultado no vetor aux
        multiplicacao_de_matriz_por_vetor(n, matriz_c, x_antigo, aux);
        // Finaliza o cálculo de C * Xk + g ao somar os vetores g e aux 
        // inserindo o resultado em x_novo
        soma_vetores(n, vetor_g, aux, x_novo);
        erro = calcula_erro(n, x_novo, x_antigo);

        for(int k = 0; k < n; k++) x_antigo[k] = x_novo[k]; // Xk+1 vira Xk para a próxima iteração
        i++;
    }

    printf("Solução (após %d iterações com erro de %.10f):\n", i, erro);
    for(int j = 0; j < n; j++) printf("   x%d: %lf\n", j + 1, x_novo[j]);

    // Libera memória
    for(int k = 0; k < n; k++) free(matriz_c[k]);
    free(matriz_c);
    free(vetor_g);
    free(x_antigo);
    free(x_novo);
    free(aux);
}

void iterativo_de_gauss_seidel(int n, double** matriz_a, double* vetor_b, double epsilon, int max_iter)
{
    // Aloca as estruturas necessárias para Xk+1 = M * Xk+1 + N * Xk + g  
    // Inicializa um erro arbitrariamente grande para iniciar o laço principal
    double erro = 1000000;
    double** matriz_m = matriz_dinamica(n, n); // Triangular inferior dos coeficientes
    double** matriz_n = matriz_dinamica(n, n); // Triangular superior dos coeficientes
    double* x_antigo = malloc(n * sizeof(double));
    double* x_novo = malloc(n * sizeof(double));
    double* vetor_g = malloc(n * sizeof(double));

    for (int i = 0; i < n; i++) 
    {
        for (int j = 0; j < n; j++) 
        {
            if (j < i) matriz_m[i][j] = -matriz_a[i][j] / matriz_a[i][i];  // parte inferior (com sinal trocado)
            else matriz_m[i][j] = 0;
        
            if (j > i) matriz_n[i][j] = -matriz_a[i][j] / matriz_a[i][i];  // parte superior (com sinal trocado)
            else matriz_n[i][j] = 0;
        }
    }

    // Preenche os vetores com zeros e monta o vetor g
    for(int i = 0; i < n; i++)
    {
        x_novo[i] = 0;
        x_antigo[i] = 0;
        vetor_g[i] = vetor_b[i] / matriz_a[i][i];
    }

    int iter = 0;
    while(iter < max_iter && erro > epsilon)
    {
        for(int i = 0; i < n; i++)
        {
            double m_vezes_xk_mais_um = 0;
            double n_vezes_xk = 0;
            for(int j = 0; j < n; j++)
            {
                m_vezes_xk_mais_um += matriz_m[i][j] * x_novo[j];
                n_vezes_xk += matriz_n[i][j] * x_antigo[j];
            }

            x_novo[i] = m_vezes_xk_mais_um + n_vezes_xk + vetor_g[i]; // Atualiza imediatamente Xk+1
        }
        
        erro = calcula_erro(n, x_novo, x_antigo);
        for(int k = 0; k < n; k++) x_antigo[k] = x_novo[k]; // Xk+1 vira Xk para a próxima iteração
        iter++;
    }

    printf("Solução (após %d iterações com erro de %.10f):\n", iter, erro);
    for (int j = 0; j < n; j++) printf("   x%d: %lf\n", j + 1, x_novo[j]);

    // Libera memória
    free(x_antigo);
    free(x_novo);
    free(vetor_g);
    for(int i = 0; i < n; i++)
    {
        free(matriz_m[i]);
        free(matriz_n[i]);
    }
    free(matriz_m);
    free(matriz_n);
}