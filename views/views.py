# controller/controller.py
from model import modelo
from views import views

def crear_contacto(nombre, telefono, email, fecha_nacimiento, domicilio):
    modelo.agregar_contacto(nombre, telefono, email, fecha_nacimiento, domicilio)
    views.mostrar_mensaje(f" Contacto '{nombre}' agregado correctamente.")

def listar_contactos():
    views.mostrar_contactos(modelo.contactos)

def actualizar_contacto(nombre, **kwargs):
    modelo.modificar_contacto(nombre, **kwargs)
    listar_contactos()

def borrar_contacto(nombre):
    modelo.eliminar_contacto(nombre)
    listar_contactos()
