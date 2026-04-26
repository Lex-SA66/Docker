CC      := gcc
CFLAGS  := -Wall -O2

SRC_DIR     := src
SCRIPT_DIR  := scripts
OBJ_DIR     := obj
BIN_DIR     := bin
OUT_DIR     := output

APP         := $(BIN_DIR)/programa_c
SOURCES     := $(wildcard $(SRC_DIR)/*.c)
OBJECTS     := $(SOURCES:$(SRC_DIR)/%.c=$(OBJ_DIR)/%.o)

GP_SCRIPT   := $(SCRIPT_DIR)/plot.gp
DATA_FILE   := $(OUT_DIR)/data.txt
IMAGE_FILE  := $(OUT_DIR)/imagen.jpg

all: prepare $(APP) run plot show_info

.PHONY: all prepare run plot clean show_info

prepare:
	@mkdir -p $(OBJ_DIR) $(BIN_DIR) $(OUT_DIR) $(SCRIPT_DIR)

$(OBJ_DIR)/%.o: $(SRC_DIR)/%.c
	@echo "Compilando $<..."
	@$(CC) $(CFLAGS) -c $< -o $@

$(APP): $(OBJECTS)
	@echo "Creando binario..."
	@$(CC) $(CFLAGS) $(OBJECTS) -o $@ -lm

run: $(APP)
	@echo "Ejecutando programa..."
	@./$(APP)

plot: $(DATA_FILE)
	@echo "Generando JPG con Gnuplot..."
	@gnuplot $(GP_SCRIPT)

show_info:
	@echo " Proceso Finalizado. Imagen guardada en $(IMAGE_FILE)"

clean:
	@rm -rf $(OBJ_DIR) $(BIN_DIR) $(OUT_DIR)