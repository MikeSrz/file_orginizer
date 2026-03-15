import os
from pathlib import Path
from Extension import Extension

class Manager():
    def __init__(self, directories = [], extensiones = [], root_dir ):
        self.directories = directories
        self.extensiones = extensiones
        self.root_dir = root_dir
