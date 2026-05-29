# Gestion-Inventario-POO
# Sistema de Gestión de Inventario - Tienda de Tecnología

## Descripción del Proyecto
Este repositorio contiene el desarrollo final del proyecto semestral: un sistema de inventario interactivo desarrollado en Python para administrar productos, registrar clientes y procesar ventas en una tienda de tecnología.

## Cumplimiento de Evaluación (Conceptos POO)
El sistema fue diseñado aplicando fuertemente la Programación Orientada a Objetos (POO):
* **Clases y Objetos:** Se implementaron las entidades principales del modelo de negocio (`Producto`, `Cliente`, `Inventario` y `Venta`).
* **Herencia:** Implementada en la gestión de movimientos (`MovimientoEntrada`, `MovimientoSalida`, `MovimientoTraslado`), los cuales heredan sus atributos base de la superclase abstracta `Movimiento`.
* **Composición:** La clase `SistemaInventario` actúa como el gestor principal, conteniendo y coordinando instancias de `Inventario` y listas de `Ventas`.
* **Encapsulamiento:** Se utilizaron métodos específicos (como `reducir_stock` o `aumentar_stock`) para proteger y manipular los datos sin acceder directamente a los atributos.

## Contenido del Repositorio
* `SiS_Inventario.py`: Código fuente con toda la implementación en Python.
* `_TIENDA DE TECNOLOGIA.pdf`: Documento completo con el análisis del problema, los objetivos y los diagramas UML del sistema.
