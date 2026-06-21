# Sistema de Gestión de Restaurante (POO en Python)

### Estudiante: Manuel Rafael Ayala Arevalo

## Descripción del Sistema
Este sistema es una aplicación de consola desarrollada en Python aplicando Programación Orientada a Objetos. Permite modelar productos del menú y clientes asignados a mesas, coordinando todo mediante un servicio que calcula automáticamente el consumo final.

## Explicación de la Estructura
* **modelos/**: Contiene las clases `Producto` y `Cliente` (moldes de los datos).
* **servicios/**: Contiene la clase `Restaurante` que maneja las acciones lógicas (agregar al menú, registrar órdenes).
* **main.py**: Arranca el programa y coordina las pruebas visuales en consola.

## Reflexión sobre la Modularidad
La separación de responsabilidades facilita el mantenimiento del software. Al aislar las funciones en archivos independientes, podemos actualizar o corregir partes específicas del código (como los precios o impuestos) sin alterar o romper el funcionamiento general del sistema.