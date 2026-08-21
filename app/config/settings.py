import os
from dotenv import load_dotenv # Aqui importamos python-dotenv

load_dotenv() # Aqui cargamos las variables del archivo .env

APP_NAME = os.getenv("APP_NAME", "Sistema Usuarios")  # Aqui se obtiene el valor de APP_NAME y se almacena en la variable
APP_VERSION = os.getenv("APP_VERSION", "1.0") 
ADMIN_USER = os.getenv("ADMIN_USER", "admin")