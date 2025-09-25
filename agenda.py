
from model import controller

controller.crear_contacto("juan bello","123456789","juan13@hotmail.com","calle falsa b12 c14")
controller.crear_contacto("tatiana tuerta","987654321","tatiana@gmail.com","avenida_conpaz b2 c5")

controller.listar_contactos()

controller.actualizar_contacto("Juan beloo", telefono="111222333")
controller.borrar_contacto("tatiana tuerta")