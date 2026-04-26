#include <stdio.h>
#include <math.h>

int main() {
    FILE *fp = fopen("output/data.txt", "w");
    if (fp == NULL) {
        printf("Error: No se pudo abrir el archivo.\n");
        return 1;
    }
    for (int i = 0; i < 100; i++) {
        fprintf(fp, "%d %f\n", i, sin(i * 0.1));
    }
    fclose(fp);
    printf("Datos generados correctamente en output/data.txt\n");
    return 0;
}