import os
import random
import datetime
from PIL import Image 

def generar_collage(texto, carpeta_base_letras):
    ALTURA_FIJA = 300 
    FONDO_COLOR = (255, 255, 255)

    texto = texto.upper()
    imagenes_letras = []
    
    print(f"--- Generando palabra: '{texto}' ---")

    for caracter in texto:
        if caracter == " ":
            espacio = Image.new('RGB', (100, ALTURA_FIJA), color=FONDO_COLOR)
            imagenes_letras.append(espacio)
            continue
            
        ruta_letra = os.path.join(carpeta_base_letras, caracter)
        
        if not os.path.isdir(ruta_letra):
            print(f"⚠️ Falta carpeta para: '{caracter}'.")
            espacio = Image.new('RGB', (100, ALTURA_FIJA), color=(200, 200, 200))
            imagenes_letras.append(espacio)
            continue
            
        archivos = [f for f in os.listdir(ruta_letra) if f.lower().endswith(('jpg', 'png', 'jpeg'))]
        
        if not archivos: continue
            
        archivo_elegido = random.choice(archivos)
        try:
            img = Image.open(os.path.join(ruta_letra, archivo_elegido))
            porcentaje = ALTURA_FIJA / float(img.size[1])
            ancho_nuevo = int((float(img.size[0]) * float(porcentaje)))
            img = img.resize((ancho_nuevo, ALTURA_FIJA), Image.Resampling.LANCZOS)
            imagenes_letras.append(img)
        except: pass

    if not imagenes_letras: return

    ancho_total = sum(i.width for i in imagenes_letras)
    imagen_final = Image.new('RGB', (ancho_total, ALTURA_FIJA), color=FONDO_COLOR)

    pos_x = 0
    for img in imagenes_letras:
        imagen_final.paste(img, (pos_x, 0))
        pos_x += img.width

    carpeta_resultados = os.path.join(os.getcwd(), "collages_listos")
    os.makedirs(carpeta_resultados, exist_ok=True)
    
    marca_tiempo = datetime.datetime.now().strftime("%H%M%S")
    nombre_archivo = f"{texto.replace(' ', '_')}_{marca_tiempo}.jpg"
    ruta_final = os.path.join(carpeta_resultados, nombre_archivo)
    
    imagen_final.save(ruta_final)
    print(f"✅ Collage guardado en: {ruta_final}")
    imagen_final.show()

if __name__ == "__main__":
    # Configuración por defecto
    CARPETA_LETRAS = os.path.join(os.getcwd(), "letras_procesadas")
    
    # Puedes cambiar la palabra aquí
    PALABRA = "HOLA MUNDO" 
    
    if os.path.exists(CARPETA_LETRAS):
        generar_collage(PALABRA, CARPETA_LETRAS)
    else:
        print("❌ No encuentro la carpeta 'letras_procesadas'. Ejecuta primero el recortador.")