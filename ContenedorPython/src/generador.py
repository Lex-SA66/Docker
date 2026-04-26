import matplotlib.pyplot as plt
import os

# Crear carpeta de salida si no existe
os.makedirs('output', exist_ok=True)

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

plt.plot(x, y, marker='o', color='blue', linestyle='-')
plt.title('Gráfico generado desde Docker con Python')
plt.grid(True)

# Guardar como PNG
plt.savefig('output/grafico.png')
print(" Imagen PNG generada exitosamente en la carpeta output/")