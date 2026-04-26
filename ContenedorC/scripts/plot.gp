set terminal jpeg size 800,600
set output 'output/imagen.jpg'
set title 'Generacion de Imagen JPG desde C y Docker'
set grid
plot 'output/data.txt' with linespoints title 'Onda Senoidal' lw 2