markdown
# ✂️ Ransom Note Generator

**Ransom Note Generator** es una herramienta de *Creative Coding* escrita en Python. Su objetivo es generar tipografías y composiciones visuales estilo "collage" (o nota de secuestro) a partir de fotografías de carteles callejeros reales.

El proyecto permite un flujo de trabajo completo: desde la extracción manual de letras de tus propias fotos hasta la generación procedural de frases nuevas.

![Demo](https://img.shields.io/badge/Status-Active-success) ![Python](https://img.shields.io/badge/Python-3.x-blue) ![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green) ![Pillow](https://img.shields.io/badge/Pillow-10.x-yellow)

---

## 🚀 Características Principales

- **Extracción Manual de Letras**: Interfaz visual para recortar letras de fotos personales.
- **Generación Procedural**: Crea collages únicos combinando diferentes versiones de cada letra.
- **Organización Automática**: Clasifica los recortes en carpetas por letra.
- **Exportación Flexible**: Guarda tus creaciones en alta calidad.

---

## 📦 Requisitos del Sistema

- **Python 3.x**
- **Dependencias**:
  - `opencv-python`
  - `Pillow`
  - `numpy`

---

## 🔧 Instalación

1. **Clona o descarga** el repositorio:
```bash
git clone <url-del-repositorio>
cd ransom-note-generator
Instala las dependencias:

bash
pip install -r requirements.txt
Recomendación: Usa un entorno virtual para evitar conflictos entre paquetes.

📂 Estructura del Proyecto
text
ransom-note-generator/
├── fotos_entrada/       # (Usuario) Coloca aquí tus fotos originales
├── letras_procesadas/   # (Automático) Recortes organizados por letra (A/, B/, C/...)
├── collages_listos/     # (Automático) Collages finales generados
├── recortador.py        # Herramienta de extracción de letras
├── collage.py           # Generador de collages
├── requirements.txt     # Dependencias de Python
├── .gitignore          # Archivos excluidos de Git
└── README.md           # Esta documentación
🎮 Guía de Uso
Paso 1: Preparar las Fotos
Crea una carpeta llamada fotos_entrada en la raíz del proyecto.

Coloca dentro todas tus fotos de carteles callejeros.

Paso 2: Extraer Letras (recortador.py)
bash
python recortador.py
Controles del Recortador:
Tecla/Acción	Función
Click + Arrastrar	Dibujar área de recorte (ROI)
ENTER o ESPACIO	Confirmar selección
Teclas A-Z	Guardar recorte en carpeta de esa letra
N	Pasar a la siguiente foto
C	Cancelar recorte actual
ESC	Salir del programa
Flujo de Trabajo:
DIBUJAR: Selecciona una letra con el mouse

CONFIRMAR: Presiona ENTER o ESPACIO

GUARDAR: Presiona la tecla de la letra correspondiente (ej: 'A' para guardar una A)

Paso 3: Generar Collage (collage.py)
Abre collage.py y edita la variable al final del archivo:

python
PALABRA = "TU TEXTO AQUÍ"
Ejecuta el generador:

bash
python collage.py
El collage se guardará automáticamente en collages_listos/ con un nombre basado en la hora.

🎨 Personalización
Puedes modificar collage.py para ajustar:

Tamaño de salida

Espaciado entre letras

Color de fondo

Criterios de selección de letras

🤝 Contribuir
Las contribuciones son bienvenidas. Por favor:

Haz un Fork del proyecto

Crea una rama para tu feature (git checkout -b feature/AmazingFeature)

Haz commit de tus cambios (git commit -m 'Add AmazingFeature')

Push a la rama (git push origin feature/AmazingFeature)

Abre un Pull Request

📝 Autor
Julián Di Pietro - Proyecto personal de exploración en Creative Coding, visión por computadora y diseño generativo.

⚖️ Licencia
Este proyecto está disponible para uso educativo y personal. Por favor, consulta al autor para otros usos.

🐛 Solución de Problemas
Problema: OpenCV no se instala correctamente.
Solución:

bash
pip install opencv-python-headless
Problema: No se ven las imágenes en el recortador.
Solución: Asegúrate de que las fotos estén en formato compatible (JPG, PNG) y en la carpeta fotos_entrada.

🔮 Próximas Características
Interfaz gráfica unificada

Ajuste automático de contraste y brillo

Soporte para caracteres especiales (ñ, acentos)

Modo batch para procesar múltiples frases