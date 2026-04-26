# Proyecto Docker

## 1. Introducción a Docker y Contenedores

Docker es una plataforma de software que permite empaquetar aplicaciones junto con todas sus dependencias, librerías, configuraciones y entorno de ejecución dentro de unidades portables llamadas contenedores. Esto garantiza que una aplicación funcione de forma consistente en diferentes equipos y sistemas operativos.

### Conceptos Clave
* **Imagen**: Una plantilla inmutable que contiene el sistema base, los archivos y la configuración necesaria para ejecutar una aplicación.
* **Contenedor**: Una instancia en ejecución de una imagen que puede iniciarse, detenerse y eliminarse. A diferencia de una máquina virtual, comparte el núcleo del sistema anfitrión y aísla procesos, red y almacenamiento.
* **Dockerfile**: Un archivo de texto con las instrucciones para construir una imagen de forma automática.
* **Volúmenes**: Permiten persistir datos fuera del ciclo de vida del contenedor y son útiles para carpetas de trabajo compartidas.

### Ventajas de la Virtualización Ligera
* **Rapidez**: Los contenedores son más rápidos de crear e iniciar que las máquinas virtuales.
* **Ligereza**: Consumen menos recursos al compartir el kernel del anfitrión.
* **Portabilidad**: Facilitan la consistencia entre los entornos de desarrollo, pruebas y producción.

---

## 2. Estructura del Repositorio

Para este proyecto, el repositorio se ha organizado de la siguiente manera:

```text
Proyecto_Docker_IoT/
├── .gitignore          (Excluye archivos binarios, temporales y carpetas de salida)
├── README.md           (Documentación completa del proyecto)
├── Evidencias/         (Capturas de pantalla de la ejecución exitosa)
├── Contenedor_C/       (Proyecto Inicial: Programa en C que genera JPG)
│   ├── Dockerfile      (Instrucciones basadas en Ubuntu 22.04)
│   ├── Makefile        (Reglas de compilación y ejecución automática)
│   ├── src/            (Código fuente del programa en C)
│   ├── scripts/        (Scripts de Gnuplot para la generación de imagen)
│   └── output/         (Carpeta de salida para el archivo JPG resultante)
└── Contenedor_Python/  (Proyecto Adicional: Gráfico PNG desde Python)
    ├── Dockerfile      (Instrucciones para entorno Python ligero)
    └── src/            (Script en Python para generación de gráficos)
```

---

## 3. Guía de Ejecución - Contenedor Inicial (C -> JPG)

Este contenedor utiliza una imagen base de Ubuntu 22.04 e instala herramientas de compilación (`build-essential`) y graficación (`gnuplot`).

### Pre-requisitos
* Tener instalado Docker Desktop en el equipo.
* Asegurarse de que Docker Desktop esté activo y el motor (Engine) funcionando.

### Pasos para Windows (CMD):

**1. Construcción de la Imagen:**
Navegue a la carpeta `Contenedor_C` y ejecute:
```cmd
docker build -t contenedor_c_jpg .
```

**2. Ejecución del Contenedor:**
Utilice el siguiente comando para compilar el código y generar la imagen:
```cmd
docker run -ti --rm -v "%cd%:/usr/src/app" contenedor_c_jpg
```

---

## 4. Guía de Ejecución - Contenedor Adicional (Python -> PNG)

Como propuesta adicional para la tarea individual, se desarrolló este contenedor que encapsula un entorno de análisis de datos sin necesidad de instalar Python en el sistema anfitrión.

### Documentación del Proceso Adicional
* **Objetivo**: Ejecutar un script de Python que genere un gráfico estadístico en formato PNG.
* **Tecnologías**: Se utiliza la imagen base `python:3.9-slim` y la librería `matplotlib`.
* **Funcionamiento**: El contenedor instala las dependencias necesarias, procesa datos numéricos y exporta el gráfico a través de un volumen compartido.

### Pasos para Windows (CMD):

**1. Construcción de la Imagen:**
```cmd
cd ../Contenedor_Python
docker build -t contenedor_python_png .
```

**2. Ejecución del Contenedor:**
```cmd
docker run -ti --rm -v "%cd%:/usr/src/app" contenedor_python_png
```

---

## 5. Evidencias de Ejecución

A continuación se presentan las capturas de pantalla que validan el correcto funcionamiento de ambos contenedores.

### Contenedor Inicial (C)
**1. Construcción de la imagen Docker:**
![Construcción C](Evidencias/captura1.png)

**2. Ejecución del contenedor:**
![Ejecución C](Evidencias/captura2.png)

**3. Imagen JPG generada:**
![Salida C](Evidencias/captura3.png)

### Contenedor Adicional (Python)
**4. Construcción de la imagen Docker:**
![Construcción Python](Evidencias/captura4.png)

**5. Ejecución del contenedor:**
![Ejecución Python](Evidencias/captura5.png)

**6. Imagen PNG generada:**
![Salida Python](Evidencias/captura6.png)

---

## 6. Conclusiones

Docker permitió construir un entorno repetible y aislado para compilar y ejecutar proyectos técnicos complejos. Mediante el uso de Dockerfile y volúmenes, se logró convertir configuraciones complejas en procesos declarativos y fáciles de compartir, reduciendo la fricción entre diferentes equipos y sistemas operativos.

---

## 7. Notas Importantes

* **Carpeta Evidencias**: Asegúrese de que las capturas de pantalla estén guardadas en la carpeta `/Evidencias` con los nombres exactos (`captura1.png`, etc.) para que se visualicen correctamente en este documento.
* **Comandos en Windows**: Los comandos proporcionados utilizan `%cd%` para el Símbolo del Sistema (CMD). Si utiliza PowerShell, debe reemplazarlo por `${PWD}`.
* **Archivo .gitignore**: Configurado para ignorar los archivos temporales, manteniendo limpio el repositorio pero permitiendo la subida de las capturas en la carpeta `/Evidencias`.