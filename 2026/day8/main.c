#include <stdio.h>

int main(void) {
    FILE *arquivo = fopen("input.txt", "r");
    if (arquivo == NULL) {
        perror("Não abriu o arquivo");
        return 1;
    }

    char linha[100];
    while (fgets(linha, sizeof(linha), arquivo) != NULL) {
        printf("%s", linha);
    }

    fclose(arquivo);
    return 0;
}
