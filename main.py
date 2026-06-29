import time
import shutil
import os
import sys

carpeta = "C:\Users\Apolo\Downloads\ELIMINAR"
tiempo = 30 #segundos

time.sleep(tiempo)

#borrar carpeta
if os.path.exists(carpeta):
    shutil.rmtree(carpeta)

#borrar el  script
archivo_actual = sys.argv[0]
time.sleep(1)
os.remove(archivo_actual)