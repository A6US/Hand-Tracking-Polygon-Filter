# Hand Tracking Polygon Filter

Este proyecto es una aplicación de visión artificial en tiempo real que permite aplicar filtros dinámicos a una región del video delimitada por el movimiento de las manos. 

## Cómo funciona
El programa detecta los dedos pulgar e índice de ambas manos para crear un polígono dinámico. El filtro seleccionado solo se aplica al área contenida dentro de ese polígono mediante el uso de máscaras de NumPy.

### Filtros disponibles (Teclas 1-7):
1. **Blanco y Negro**
2. **Rojo**
3. **Verde**
4. **Azul**
5. **Colores Invertidos**
6. **Imagen Invertida**
7. **Imagen Distorsionada**
- Presiona **0** para desactivar los filtros.

## Requisitos e Instalación
1. Tener instalado Python.
2. Instalar dependencias:
   ```bash
   pip install opencv-python mediapipe numpy