# Imagen base estable
FROM ubuntu:22.04

# Configuracion de entorno no interactivo
ENV DEBIAN_FRONTEND=noninteractive

# Dependencias graficas y de compilacion
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    gnuplot \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /usr/src/app

COPY . .

# Comando por defecto al iniciar el contenedor
CMD ["make", "all"]