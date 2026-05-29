from datetime import datetime
IVA = 0.19

def formato_cop(valor):
    return f"${valor:,.0f} COP"


class Producto:

    def __init__(
        self,
        id_producto,
        nombre,
        marca,
        precio,
        stock,
        ram=None,
        almacenamiento=None
    ):

        self.id_producto = id_producto
        self.nombre = nombre
        self.marca = marca
        self.precio = precio
        self.stock = stock
        self.ram = ram
        self.almacenamiento = almacenamiento

    def reducir_stock(self, cantidad):

        if cantidad > self.stock:
            raise ValueError(
                f"Stock insuficiente para {self.nombre}"
            )

        self.stock -= cantidad

    def aumentar_stock(self, cantidad):

        self.stock += cantidad

    def __str__(self):

        specs = ""

        if self.ram and self.almacenamiento:

            specs = (
                f" | {self.ram} RAM "
                f"- {self.almacenamiento}"
            )

        return (
            f"[{self.id_producto}] "
            f"{self.nombre} "
            f"({self.marca})"
            f"{specs} - "
            f"{formato_cop(self.precio)} "
            f"| Stock: {self.stock}"
        )

class Cliente:

    def __init__(self, id_cliente, nombre):

        self.id_cliente = id_cliente
        self.nombre = nombre

    def __str__(self):

        return (
            f"[{self.id_cliente}] "
            f"{self.nombre}"
        )

class Movimiento:

    def __init__(self, producto, cantidad, tipo):

        self.producto = producto
        self.cantidad = cantidad
        self.tipo = tipo
        self.fecha = datetime.now()

    def registrar(self):

        return (
            f"{self.fecha.strftime('%d/%m/%Y %H:%M')} "
            f"| {self.tipo} "
            f"| {self.producto.nombre} "
            f"| Cantidad: {self.cantidad}"
        )

class MovimientoEntrada(Movimiento):

    def __init__(self, producto, cantidad):

        super().__init__(
            producto,
            cantidad,
            "ENTRADA"
        )


class MovimientoSalida(Movimiento):

    def __init__(self, producto, cantidad):

        super().__init__(
            producto,
            cantidad,
            "SALIDA"
        )


class MovimientoTraslado(Movimiento):

    def __init__(self, producto, cantidad):

        super().__init__(
            producto,
            cantidad,
            "TRASLADO"
        )

class Inventario:

    def __init__(self):

        self.productos = {}
        self.movimientos = []

    def agregar_producto(self, producto):

        self.productos[
            producto.id_producto
        ] = producto

        movimiento = MovimientoEntrada(
            producto,
            producto.stock
        )

        self.movimientos.append(
            movimiento
        )

    def obtener_producto(
        self,
        id_producto
    ):

        return self.productos.get(
            id_producto
        )

    def mostrar_inventario(self):

        print("\n===== INVENTARIO =====")

        for producto in self.productos.values():

            print(producto)

    def alerta_stock(self, limite=5):

        print("\n===== STOCK BAJO =====")

        encontrado = False

        for producto in self.productos.values():

            if producto.stock <= limite:

                print(producto)

                encontrado = True

        if not encontrado:

            print(
                "No hay productos "
                "con stock bajo."
            )

    def registrar_movimiento(
        self,
        movimiento
    ):

        self.movimientos.append(
            movimiento
        )

    def mostrar_movimientos(self):

        print("\n===== HISTORIAL =====")

        if not self.movimientos:

            print(
                "No hay movimientos "
                "registrados."
            )

            return

        for movimiento in self.movimientos:

            print(
                movimiento.registrar()
            )


class Venta:

    def __init__(self, cliente):

        self.cliente = cliente
        self.items = []
        self.fecha = datetime.now()

    def agregar_item(
        self,
        producto,
        cantidad
    ):

        subtotal = (
            producto.precio * cantidad
        )

        self.items.append(
            (
                producto,
                cantidad,
                subtotal
            )
        )

    def calcular_totales(self):

        subtotal = sum(
            item[2]
            for item in self.items
        )

        iva = subtotal * IVA

        total = subtotal + iva

        return subtotal, iva, total

    def mostrar_factura(self):

        subtotal, iva, total = (
            self.calcular_totales()
        )

        print(
            "\n========== FACTURA =========="
        )

        print(
            f"Cliente: "
            f"{self.cliente.nombre}"
        )

        print(
            f"Fecha: "
            f"{self.fecha.strftime('%d/%m/%Y %H:%M')}"
        )

        print("-----------------------------")

        for producto, cantidad, sub in self.items:

            print(
                f"{producto.nombre} "
                f"x{cantidad} "
                f"= {formato_cop(sub)}"
            )

        print("-----------------------------")

        print(
            f"Subtotal: "
            f"{formato_cop(subtotal)}"
        )

        print(
            f"IVA (19%): "
            f"{formato_cop(iva)}"
        )

        print(
            f"TOTAL: "
            f"{formato_cop(total)}"
        )

        print("=============================")


class SistemaInventario:

    def __init__(self):

        self.inventario = Inventario()
        self.clientes = {}
        self.ventas = []

    def registrar_cliente(
        self,
        cliente
    ):

        self.clientes[
            cliente.id_cliente
        ] = cliente

    def registrar_producto(
        self,
        producto
    ):

        self.inventario.agregar_producto(
            producto
        )

    def buscar_cliente(
        self,
        id_cliente
    ):

        return self.clientes.get(
            id_cliente
        )

    def realizar_venta(
        self,
        id_cliente,
        lista_compras
    ):

        cliente = self.buscar_cliente(
            id_cliente
        )

        if not cliente:

            print("Cliente no encontrado")

            return

        
        
        
        for id_producto, cantidad in lista_compras:

            producto = (
                self.inventario.obtener_producto(
                    id_producto
                )
            )

            if not producto:

                print(
                    f"Producto "
                    f"{id_producto} "
                    f"no existe"
                )

                return

            if cantidad > producto.stock:

                print(
                    f"Stock insuficiente para "
                    f"{producto.nombre}"
                )

                return

        venta = Venta(cliente)

        
        
        
        for id_producto, cantidad in lista_compras:

            producto = (
                self.inventario.obtener_producto(
                    id_producto
                )
            )

            
            if producto is None:
                continue

            producto.reducir_stock(
                cantidad
            )

            venta.agregar_item(
                producto,
                cantidad
            )

            movimiento = MovimientoSalida(
                producto,
                cantidad
            )

            self.inventario.registrar_movimiento(
                movimiento
            )

        self.ventas.append(venta)

        venta.mostrar_factura()





def menu():

    sistema = SistemaInventario()

    
    
    sistema.registrar_producto(
        Producto(
            1,
            "Laptop",
            "HP",
            2500000,
            10,
            "16GB",
            "512GB"
        )
    )

    sistema.registrar_producto(
        Producto(
            2,
            "Celular",
            "Samsung",
            1800000,
            8,
            "8GB",
            "256GB"
        )
    )

    sistema.registrar_producto(
        Producto(
            3,
            "Audifonos",
            "Sony",
            350000,
            15
        )
    )

    while True:

        print(
            "\n===== SISTEMA DE INVENTARIO ====="
        )

        print("1. Ver inventario")

        print("2. Registrar cliente")

        print("3. Realizar venta")

        print("4. Ver alertas de stock")

        print(
            "5. Ver historial de movimientos"
        )

        print("6. Salir")

        opcion = input(
            "Seleccione una opción: "
        )

        
        
        
        if opcion == "1":

            sistema.inventario.mostrar_inventario()

        
        
        
        elif opcion == "2":

            nombre = input(
                "Nombre del cliente: "
            )

            id_cliente = (
                len(sistema.clientes) + 1
            )

            cliente = Cliente(
                id_cliente,
                nombre
            )

            sistema.registrar_cliente(
                cliente
            )

            print("Cliente registrado")

        
        
        
        elif opcion == "3":

            try:

                id_cliente = int(
                    input(
                        "ID del cliente: "
                    )
                )

                compras = []

                while True:

                    id_producto = int(
                        input(
                            "ID del producto: "
                        )
                    )

                    cantidad = int(
                        input(
                            "Cantidad: "
                        )
                    )

                    compras.append(
                        (
                            id_producto,
                            cantidad
                        )
                    )

                    continuar = input(
                        "¿Agregar otro producto? (s/n): "
                    )

                    if continuar.lower() != "s":

                        break

                sistema.realizar_venta(
                    id_cliente,
                    compras
                )

            except ValueError:

                print("Entrada inválida")

        
        
        
        elif opcion == "4":

            sistema.inventario.alerta_stock()

        
    
        
        elif opcion == "5":

            sistema.inventario.mostrar_movimientos()

        
        
    
        elif opcion == "6":

            print(
                "Saliendo del sistema..."
            )

            break

        else:

            print("Opción inválida")



if __name__ == "__main__":

    menu()