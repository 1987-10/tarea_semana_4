from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre_restaurante: str):
        self.nombre_restaurante = nombre_restaurante
        self.menu = []        
        self.pedidos = {}     

    def agregar_al_menu(self, producto: Producto):
        self.menu.append(producto)
        print(f"[Menú] Añadido con éxito: {producto.nombre}")

    def mostrar_menu(self):
        print(f"\n--- MENÚ DE {self.nombre_restaurante.upper()} ---")
        if not self.menu:
            print("El menú está vacío por el momento.")
            return
        for prod in self.menu:
            print(f" * {prod}")
        print("-" * 30)

    def registrar_pedido(self, cliente: Cliente, lista_productos: list):
        self.pedidos[cliente] = lista_productos
        print(f"[Pedido] Registrado para {cliente.nombre} en Mesa {cliente.mesa}.")

    def mostrar_ordenes_activas(self):
        print(f"\n--- ÓRDENES ACTIVAS EN {self.nombre_restaurante.upper()} ---")
        if not self.pedidos:
            print("No hay órdenes activas.")
            return

        for cliente, productos in self.pedidos.items():
            print(f"\n{cliente}")
            print(" Detalle del consumo:")
            total_cuenta = 0
            for prod in productos:
                print(f"  - {prod.nombre}: ${prod.precio:.2f}")
                total_cuenta += prod.precio
            print(f" Total a Pagar: ${total_cuenta:.2f}")
        print("-" * 40)