# Aqui en esta clase se administran los usuarios

from .validaciones import validar_nombre, validar_edad


class GestorUsuarios:

    def __init__(self):
        self.usuarios = []  # Aqui es donde se guardan los usuarios 

    def registrar_usuario(self, nombre, edad):  # Aqui en esta funcion se registran el nombre y la edad
        nombre = validar_nombre(nombre)  # Aqui se llevan los datos a el archivo de validaciones
        edad = validar_edad(edad)

        usuario = {
            "nombre": nombre,
            "edad": edad
        }

        self.usuarios.append(usuario)  # Aqui se van guardando en la lista 

    def listar_usuarios(self):
        return self.usuarios

    def buscar_usuario(self, nombre):
        nombre = nombre.strip().lower()

        for usuario in self.usuarios:
            if usuario["nombre"].lower() == nombre:
                return usuario

        return None