# Usamos una imagen oficial de Python ligera
FROM python:3.9-slim

WORKDIR /usr/src/app

# Instalamos la libreria para graficar
RUN pip install matplotlib

COPY . .

# Ejecutamos el script
CMD ["python", "src/generador.py"]