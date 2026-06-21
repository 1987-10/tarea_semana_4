from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    mi_restaurante = Restaurante("Gourmet del Austro")

    p1 = Producto("Locro de Papas", 4.50, "Entrada")
    p2 = Producto("Mote Pillo con Carne", 7.50, "Plato Fuerte")
    p3 = Producto("Helado de Paila", 2.50, "Postre")
    p4 = Producto("Jugo de Mora", 1.80, "Bebida")

    mi_restaurante.agregar_al_menu(p1)
    mi_restaurante.agregar_al_menu(p2)
    mi_restaurante.agregar_al_menu(p3)
    mi_restaurante.agregar_al_menu(p4)

    mi_restaurante.mostrar_menu()

    cliente1 = Cliente("Alexandra Guzman", 4)
    cliente2 = Cliente("María Paz Ayala", 2)

    mi_restaurante.registrar_pedido(cliente1, [p1, p2, p4])
    mi_restaurante.registrar_pedido(cliente2, [p2, p3])

    mi_restaurante.mostrar_ordenes_activas()

if __name__ == "__main__":
    main()