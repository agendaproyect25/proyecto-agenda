# model/modelo.py
contactos = []
contacto = {"nombre":'', "apellido":'',"email":"","tel":''}

def agregar_contacto(contacto):

    if contacto in contactos:
        return None

    contactos.append(contacto)
    return contacto

def listar_contactos():
    ...
def modificar_contacto():
    ...
def eliminar_contacto():
    ...