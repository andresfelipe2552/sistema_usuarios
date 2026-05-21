usuarios = []

def registrar_usuario(nombre, edad):
    usuario = {"nombre": nombre, "edad": edad}
    usuarios.append(usuario)
    return usuario


def listar_usuarios():
    return usuarios


def buscar_usuario(nombre):
    return [u for u in usuarios if u["nombre"] == nombre]