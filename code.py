import time

class Nodo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.conexiones = []

    def agregar_conexion(self, nodo):
        self.conexiones.append(nodo)

    def eliminar_conexion(self, nodo):
        self.conexiones.remove(nodo)

    def enviar_mensaje(self, mensaje):
        print(f"{self.nombre} envía: '{mensaje}'")
        for nodo in self.conexiones:
            nodo.recibir_mensaje(mensaje)

    def recibir_mensaje(self, mensaje):
        print(f"{self.nombre} recibe: '{mensaje}'")


# Creación de nodos
servidor  = Nodo("Servidor")
cliente1  = Nodo("Cliente1")
cliente2  = Nodo("Cliente2")
cliente3  = Nodo("Cliente3")

# Establecimiento de conexiones
servidor.agregar_conexion(cliente1)
servidor.agregar_conexion(cliente2)
servidor.agregar_conexion(cliente3)
cliente1.agregar_conexion(servidor)
cliente2.agregar_conexion(servidor)
cliente3.agregar_conexion(servidor)

# Comunicación inicial
servidor.enviar_mensaje("¡Hola a todos!")

# --- Actividad: desconexión y reconexión dinámica ---

print("\nSimulando desconexión y reconexión dinámica...")
time.sleep(2)

# Desconexión de cliente2
servidor.eliminar_conexion(cliente2)
cliente2.eliminar_conexion(servidor)
print("\nCliente2 desconectado.")
time.sleep(2)

servidor.enviar_mensaje("¡Hola a todos menos cliente 2!")
time.sleep(2)

# Reconexión de cliente2
servidor.agregar_conexion(cliente2)
cliente2.agregar_conexion(servidor)
print("Cliente2 reconectado.\n")
time.sleep(2)

# Nuevo mensaje tras la reconexión
servidor.enviar_mensaje("¡Hola de nuevo a todos!")