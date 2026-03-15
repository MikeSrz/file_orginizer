from pathlib import Path
import json
import shutil
import os
from pprint import pprint

#SRC_DIRECTORY_PATH = "./prueba"
#DST_DIRECTORY_PATH = "./ordenado"
#SRC_DIRECTORY_PATH = os.getenv("SRC_DIRECTORY_PATH")
#DST_DIRECTORY_PATH = os.getenv("DST_DIRECTORY_PATH")
SRC_DIRECTORY_PATH= "C:\\Users\\sasuk\\Downloads"
DST_DIRECTORY_PATH= "C:\\Users\\sasuk\\Downloads"

def extensions_recount(src):
    """Para mirar que extensiones tenemos en un fichero no zé"""
    folder = Path(src)
    extensions_recount = {}
    for file in folder.iterdir():
        ext = file.suffix
        extensions_recount[ext] = extensions_recount.get(ext, 0)+1
    pprint(extensions_recount)
    return 0

def main() -> int:
    """Función principal del programa."""
    extensions_file = Path("extensions.json")
    src_directory_path = Path(SRC_DIRECTORY_PATH)
    
    if not extensions_file.exists():
        print("extensions.json file not found.")
        return 1
    
    if not src_directory_path.exists():
        print(f"No existe el directorio {src_directory_path}")
        return 1
    
    with extensions_file.open("r", encoding="utf-8") as f:
        dirs = json.load(f)
                
    for file in src_directory_path.iterdir():
        if file.is_file:
            extension = file.suffix
            folder = Path(DST_DIRECTORY_PATH) / dirs.get(extension, "miscelaneous")
            folder.mkdir(parents=True, exist_ok=True)
            shutil.move(file, folder)
                
    print("Se ha completado la ordenación.")

    return 0

if __name__ == "__main__":
    main()