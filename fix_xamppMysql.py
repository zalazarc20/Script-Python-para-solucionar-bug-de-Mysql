import os
import shutil

# Definir las rutas
xampp_mysql_path = r"C:\xampp\mysql"
data_path = os.path.join(xampp_mysql_path, "data")
data_old_path = os.path.join(xampp_mysql_path, "data-old")
backup_path = os.path.join(xampp_mysql_path, "backup")

# 1. Cambiar el nombre de la carpeta 'data' a 'data-old'
if os.path.exists(data_path):
    if os.path.exists(data_old_path):
        shutil.rmtree(data_old_path)  # Eliminar data-old si ya existe
    os.rename(data_path, data_old_path)
    print(f"Renombrada la carpeta '{data_path}' a '{data_old_path}'.")
else:
    print(f"La carpeta '{data_path}' no existe.")

# 2. Crear una nueva carpeta llamada 'data'
os.makedirs(data_path, exist_ok=True)
print(f"Creada la carpeta '{data_path}'.")

# 3. Copiar todo el contenido de 'C:\xampp\mysql\backup' a la nueva carpeta 'data'
if os.path.exists(backup_path):
    for item in os.listdir(backup_path):
        src = os.path.join(backup_path, item)
        dst = os.path.join(data_path, item)
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)  # Sobrescribir si existe
        else:
            shutil.copy2(src, dst)
    print(f"Copiado el contenido de '{backup_path}' a '{data_path}'.")
else:
    print(f"La carpeta '{backup_path}' no existe.")

# 4. Copiar el archivo 'ibdata1' de 'data-old' a 'data'
ibdata1_src = os.path.join(data_old_path, "ibdata1")
ibdata1_dst = os.path.join(data_path, "ibdata1")
if os.path.exists(ibdata1_src):
    shutil.copy2(ibdata1_src, ibdata1_dst)
    print(f"Copiado el archivo '{ibdata1_src}' a '{ibdata1_dst}'.")
else:
    print(f"El archivo '{ibdata1_src}' no existe.")

# 5. Copiar las carpetas de 'data-old' a 'data', excluyendo 'mysql', 'performance_schema', y 'phpmyadmin'
excluded_folders = {"mysql", "performance_schema", "phpmyadmin"}
if os.path.exists(data_old_path):
    for item in os.listdir(data_old_path):
        src = os.path.join(data_old_path, item)
        dst = os.path.join(data_path, item)
        if os.path.isdir(src) and item not in excluded_folders:
            shutil.copytree(src, dst, dirs_exist_ok=True)  # Sobrescribir si existe
            print(f"Copiada la carpeta '{src}' a '{dst}'.")
else:
    print(f"La carpeta '{data_old_path}' no existe.")

print("Proceso completado.")