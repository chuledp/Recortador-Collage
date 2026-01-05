import cv2
import os

def recortador_letras(carpeta_origen):
    if not os.path.isdir(carpeta_origen):
        print(f"❌ Error: La carpeta '{carpeta_origen}' no existe.")
        print("Asegúrate de crearla y poner tus fotos ahí.")
        return

    ext_validas = ('.png', '.jpg', '.jpeg', '.tiff', '.bmp')
    archivos = sorted([f for f in os.listdir(carpeta_origen) if f.lower().endswith(ext_validas)])
    
    print(f"--- INICIANDO RECORTADOR PARA {len(archivos)} IMÁGENES ---")
    
    # Creamos la carpeta de salida automáticamente dentro de la carpeta del script
    carpeta_salida_base = os.path.join(os.getcwd(), "letras_procesadas")
    if not os.path.exists(carpeta_salida_base):
        os.makedirs(carpeta_salida_base)

    print(f"📂 Las letras se guardarán en: {carpeta_salida_base}")

    for archivo in archivos:
        ruta_img = os.path.join(carpeta_origen, archivo)
        img = cv2.imread(ruta_img)
        if img is None: continue

        alto_max = 900
        h, w = img.shape[:2]
        if h > alto_max:
            factor = alto_max / h
            img = cv2.resize(img, (int(w * factor), int(h * factor)))

        while True:
            try:
                r = cv2.selectROI("RECORTADOR - Dibuja y dale ENTER", img, showCrosshair=True, fromCenter=False)
            except:
                break
                
            if r[2] == 0 or r[3] == 0:
                k = cv2.waitKey(0)
                if k == ord('n') or k == ord('N'): break
                elif k == 27: cv2.destroyAllWindows(); return
                continue

            recorte = img[int(r[1]):int(r[1]+r[3]), int(r[0]):int(r[0]+r[2])]
            cv2.imshow("Recorte actual", recorte)
            
            key = cv2.waitKey(0)
            if key == 27: cv2.destroyAllWindows(); return
            
            try: char = chr(key).upper()
            except: char = '?'

            if 'A' <= char <= 'Z':
                path_letra = os.path.join(carpeta_salida_base, char)
                os.makedirs(path_letra, exist_ok=True)
                existentes = len([x for x in os.listdir(path_letra) if x.endswith('.jpg')])
                nombre_nuevo = f"{char.lower()}{existentes+1:02d}.jpg"
                cv2.imwrite(os.path.join(path_letra, nombre_nuevo), recorte)
                print(f"✅ Guardado -> {char}/{nombre_nuevo}")
                cv2.destroyWindow("Recorte actual")
            elif char == 'N':
                break
            else:
                cv2.destroyWindow("Recorte actual")

    cv2.destroyAllWindows()

if __name__ == "__main__":
    # Busca una carpeta llamada "fotos_entrada" junto al script
    ruta_default = os.path.join(os.getcwd(), "fotos_entrada")
    recortador_letras(ruta_default)