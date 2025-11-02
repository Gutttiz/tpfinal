"""
Sistema de Gestión para Tienda Online "Nadie se salva solo"
Trabajo Práctico N°5 - Laboratorio de Algoritmos y Estructuras de Datos
"""

# Importo las clases que voy a usar
from hashtable import HashTable
from cola import Queue
from pila import Stack
from arbol import Tree, TreeNode
import os

os.system("cls")

class Product:
    """Clase para representar un producto de la tienda"""
    
    def __init__(self, code, name, price, stock, category):
        self.code = code
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category
    
    def __str__(self):
        return f"[{self.code}] {self.name} - ${self.price} (Stock: {self.stock})"


class Order:
    """Clase para representar un pedido de cliente"""
    
    def __init__(self, order_number, customer, products):
        self.order_number = order_number
        self.customer = customer
        self.products = products
    
    def __str__(self):
        return f"Pedido #{self.order_number} - Cliente: {self.customer}"


class Store:
    """Clase principal que integra todas las funcionalidades de la tienda"""
    
    def __init__(self):
        # Hash table para productos (búsqueda rápida por código)
        self.products = HashTable()
        
        # Cola para procesar pedidos en orden
        self.order_queue = Queue()
        
        # Pila para historial de productos vistos (últimos 5)
        self.view_history = Stack()
        
        # Árbol para categorías jerárquicas
        self.category_tree = Tree()
        
        # Contador para números de pedido
        self.order_counter = 1
        
        # Inicializar datos
        self._initialize_data()
    
    def _initialize_data(self):
        """Carga inicial de categorías y productos de la tienda"""
        # Crear categorías
        self.category_tree.add("Comics")
        self.category_tree.add("DC Comics", "Comics")
        self.category_tree.add("Marvel", "Comics")
        self.category_tree.add("Manga", "Comics")
        self.category_tree.add("Independientes", "Comics")
        
        # Subcategorías DC
        self.category_tree.add("Batman", "DC Comics")
        self.category_tree.add("Superman", "DC Comics")
        self.category_tree.add("Wonder Woman", "DC Comics")
        self.category_tree.add("Flash", "DC Comics")
        self.category_tree.add("Justice League", "DC Comics")
        
        # Subcategorías Marvel
        self.category_tree.add("Spider-Man", "Marvel")
        self.category_tree.add("X-Men", "Marvel")
        self.category_tree.add("Avengers", "Marvel")
        self.category_tree.add("Iron Man", "Marvel")
        self.category_tree.add("Captain America", "Marvel")
        self.category_tree.add("Deadpool", "Marvel")
        
        # Subcategorías Manga
        self.category_tree.add("Shonen", "Manga")
        self.category_tree.add("Seinen", "Manga")
        
        # Cargar productos
        self._load_products()
    
    def _load_products(self):
        """Carga todos los productos disponibles en la tienda"""
        # Batman
        self.products.insert("BAT001", Product("BAT001", "Batman: Año Uno", 3500, 10, "Batman"))
        self.products.insert("BAT002", Product("BAT002", "Batman: The Dark Knight Returns", 4200, 5, "Batman"))
        self.products.insert("BAT003", Product("BAT003", "Batman: The Killing Joke", 3800, 8, "Batman"))
        self.products.insert("BAT004", Product("BAT004", "Batman: Hush", 4500, 6, "Batman"))
        self.products.insert("BAT005", Product("BAT005", "Batman: Corte de los Búhos", 4000, 7, "Batman"))
        self.products.insert("BAT006", Product("BAT006", "Batman: Muerte en la Familia", 3600, 4, "Batman"))
        self.products.insert("BAT007", Product("BAT007", "Batman: Arkham Asylum", 5000, 3, "Batman"))
        self.products.insert("BAT008", Product("BAT008", "Batman: El Largo Halloween", 4800, 5, "Batman"))
        
        # Superman
        self.products.insert("SUP001", Product("SUP001", "Superman: Red Son", 3800, 8, "Superman"))
        self.products.insert("SUP002", Product("SUP002", "Superman: All-Star Superman", 4500, 6, "Superman"))
        self.products.insert("SUP003", Product("SUP003", "Superman: Hijo Rojo", 3200, 10, "Superman"))
        self.products.insert("SUP004", Product("SUP004", "Superman: Identidad Secreta", 4000, 5, "Superman"))
        self.products.insert("SUP005", Product("SUP005", "Superman: La Muerte de Superman", 5200, 4, "Superman"))
        
        # Wonder Woman
        self.products.insert("WW001", Product("WW001", "Wonder Woman: Tierra Uno", 4200, 7, "Wonder Woman"))
        self.products.insert("WW002", Product("WW002", "Wonder Woman: Hiketeia", 3500, 5, "Wonder Woman"))
        self.products.insert("WW003", Product("WW003", "Wonder Woman: Diosa de la Guerra", 3800, 6, "Wonder Woman"))
        
        # Flash
        self.products.insert("FLA001", Product("FLA001", "Flash: Renacimiento", 3600, 8, "Flash"))
        self.products.insert("FLA002", Product("FLA002", "Flash: Flashpoint", 4800, 4, "Flash"))
        
        # Justice League
        self.products.insert("JL001", Product("JL001", "Justice League: Origin", 4000, 10, "Justice League"))
        self.products.insert("JL002", Product("JL002", "Justice League: Torre de Babel", 3800, 6, "Justice League"))
        
        # Spider-Man
        self.products.insert("SM001", Product("SM001", "Spider-Man: Kraven's Last Hunt", 4000, 12, "Spider-Man"))
        self.products.insert("SM002", Product("SM002", "Spider-Man: Blue", 3500, 8, "Spider-Man"))
        self.products.insert("SM003", Product("SM003", "Ultimate Spider-Man Vol 1", 3200, 15, "Spider-Man"))
        self.products.insert("SM004", Product("SM004", "Spider-Man: La Noche que Murió Gwen", 4500, 5, "Spider-Man"))
        self.products.insert("SM005", Product("SM005", "Spider-Man: Maximum Carnage", 5000, 4, "Spider-Man"))
        self.products.insert("SM006", Product("SM006", "Spider-Man: Into the Spider-Verse", 3800, 10, "Spider-Man"))
        
        # X-Men
        self.products.insert("XM001", Product("XM001", "X-Men: Días del Futuro Pasado", 4200, 7, "X-Men"))
        self.products.insert("XM002", Product("XM002", "X-Men: Fénix Oscura", 4800, 5, "X-Men"))
        self.products.insert("XM003", Product("XM003", "X-Men: God Loves, Man Kills", 3600, 8, "X-Men"))
        self.products.insert("XM004", Product("XM004", "X-Men: Astonishing X-Men", 4000, 6, "X-Men"))
        self.products.insert("XM005", Product("XM005", "X-Men: House of M", 5200, 4, "X-Men"))
        
        # Avengers
        self.products.insert("AVG001", Product("AVG001", "Avengers: Infinity Gauntlet", 5500, 3, "Avengers"))
        self.products.insert("AVG002", Product("AVG002", "Avengers: Endgame", 4800, 6, "Avengers"))
        self.products.insert("AVG003", Product("AVG003", "Avengers: Kree-Skrull War", 4200, 5, "Avengers"))
        self.products.insert("AVG004", Product("AVG004", "Avengers vs X-Men", 4500, 7, "Avengers"))
        
        # Iron Man
        self.products.insert("IM001", Product("IM001", "Iron Man: Extremis", 3800, 9, "Iron Man"))
        self.products.insert("IM002", Product("IM002", "Iron Man: Demon in a Bottle", 3500, 6, "Iron Man"))
        self.products.insert("IM003", Product("IM003", "Invincible Iron Man Vol 1", 3200, 10, "Iron Man"))
        
        # Captain America
        self.products.insert("CA001", Product("CA001", "Captain America: Winter Soldier", 4500, 8, "Captain America"))
        self.products.insert("CA002", Product("CA002", "Captain America: Civil War", 4800, 5, "Captain America"))
        self.products.insert("CA003", Product("CA003", "Captain America: The Death of Captain America", 4200, 6, "Captain America"))
        
        # Deadpool
        self.products.insert("DP001", Product("DP001", "Deadpool: Mata al Universo Marvel", 3600, 12, "Deadpool"))
        self.products.insert("DP002", Product("DP002", "Deadpool: Masacre", 3200, 15, "Deadpool"))
        self.products.insert("DP003", Product("DP003", "Deadpool: Good Night", 3400, 10, "Deadpool"))
        
        # Manga - Shonen
        self.products.insert("MG001", Product("MG001", "One Piece Vol 1", 2500, 20, "Shonen"))
        self.products.insert("MG002", Product("MG002", "Naruto Vol 1", 2500, 18, "Shonen"))
        self.products.insert("MG003", Product("MG003", "Dragon Ball Vol 1", 2200, 25, "Shonen"))
        self.products.insert("MG004", Product("MG004", "My Hero Academia Vol 1", 2800, 15, "Shonen"))
        self.products.insert("MG005", Product("MG005", "Demon Slayer Vol 1", 3000, 12, "Shonen"))
        self.products.insert("MG006", Product("MG006", "Jujutsu Kaisen Vol 1", 2900, 14, "Shonen"))
        self.products.insert("MG007", Product("MG007", "Bleach Vol 1", 2600, 10, "Shonen"))
        self.products.insert("MG008", Product("MG008", "Hunter x Hunter Vol 1", 2700, 8, "Shonen"))
        
        # Manga - Seinen
        self.products.insert("MG009", Product("MG009", "Berserk Vol 1", 3500, 6, "Seinen"))
        self.products.insert("MG010", Product("MG010", "Tokyo Ghoul Vol 1", 3000, 10, "Seinen"))
        self.products.insert("MG011", Product("MG011", "Attack on Titan Vol 1", 2800, 12, "Seinen"))
        self.products.insert("MG012", Product("MG012", "Vinland Saga Vol 1", 3200, 7, "Seinen"))
        
        # Independientes
        self.products.insert("IND001", Product("IND001", "The Walking Dead Vol 1", 3500, 10, "Independientes"))
        self.products.insert("IND002", Product("IND002", "Saga Vol 1", 3800, 8, "Independientes"))
        self.products.insert("IND003", Product("IND003", "Invincible Vol 1", 3600, 7, "Independientes"))
        self.products.insert("IND004", Product("IND004", "The Sandman Vol 1", 4500, 5, "Independientes"))
        self.products.insert("IND005", Product("IND005", "Watchmen", 5500, 4, "Independientes"))
        self.products.insert("IND006", Product("IND006", "V for Vendetta", 4200, 6, "Independientes"))
        self.products.insert("IND007", Product("IND007", "Sin City", 4000, 5, "Independientes"))
        self.products.insert("IND008", Product("IND008", "Hellboy Vol 1", 3400, 8, "Independientes"))
    
    # ========== GESTIÓN DE PRODUCTOS ==========
    
    def add_product(self, code, name, price, stock, category):
        """Agrega un nuevo producto al inventario"""
        product = Product(code, name, price, stock, category)
        self.products.insert(code, product)
        print(f"Producto agregado exitosamente")
    
    def search_product(self, code):
        """Busca un producto por su código único (O(1) con hash table)"""
        product = self.products.search(code)
        if product:
            self.add_to_history(product)
            print(f"\n{product}")
            return product
        else:
            print(f"Producto no encontrado")
            return None
    
    def update_product(self, code, new_price=None, new_stock=None):
        """Actualiza información de un producto existente"""
        product = self.products.search(code)
        if product:
            if new_price is not None:
                product.price = new_price
            if new_stock is not None:
                product.stock = new_stock
            print(f"Producto actualizado exitosamente")
        else:
            print(f"Producto no encontrado")
    
    def delete_product(self, code):
        """Elimina un producto del inventario"""
        if self.products.delete(code):
            print(f"Producto eliminado exitosamente")
        else:
            print(f"Producto no encontrado")
    
    def list_products(self):
        """Muestra todos los productos del inventario"""
        products = self.products.list_all()
        if products:
            for prod in products:
                print(f"{prod}")
        else:
            print("No hay productos en el inventario")
    
    # ========== PROCESAMIENTO DE PEDIDOS ==========
    
    def create_order(self, customer, product_codes):
        """Crea un nuevo pedido y lo agrega a la cola"""
        order_products = []
        for code in product_codes:
            prod = self.products.search(code)
            if prod:
                order_products.append(prod)
        
        if order_products:
            order = Order(self.order_counter, customer, order_products)
            self.order_queue.enqueue(order)
            print(f"Pedido #{self.order_counter} creado exitosamente")
            self.order_counter += 1
        else:
            print("No se pudo crear el pedido")
    
    def process_next_order(self):
        """Procesa el siguiente pedido en la cola (FIFO)"""
        order = self.order_queue.dequeue()
        if order:
            print(f"\nProcesando: {order}")
            print(f"Productos:")
            for prod in order.products:
                print(f"  - {prod}")
        else:
            print("No hay pedidos pendientes")
    
    def view_pending_orders(self):
        """Muestra todos los pedidos en cola"""
        self.order_queue.display()
    
    # ========== HISTORIAL DE PRODUCTOS VISTOS ==========
    
    def add_to_history(self, product):
        """Agrega un producto al historial (máximo 5)"""
        if self.view_history.size() >= 5:
            self.view_history.items.pop(0)
        self.view_history.push(product)
    
    def view_history_list(self):
        """Muestra los últimos productos vistos"""
        self.view_history.display()
    
    # ========== CATEGORÍAS JERÁRQUICAS ==========
    
    def create_category(self, name, parent=None):
        """Crea una nueva categoría en el árbol"""
        self.category_tree.add(name, parent)
        print(f"Categoría '{name}' creada")
    
    def show_categories(self):
        """Muestra todas las categorías en forma jerárquica"""
        self.category_tree.display()


# ========== PROGRAMA PRINCIPAL ==========

def main_menu():
    """Menú principal del sistema"""
    store = Store()
    
    while True:
        print("\n" + "="*50)
        print("TIENDA NADIE SE SALVA SOLO - Sistema de Gestión")
        print("="*50)
        print("[1] Buscar producto")
        print("[2] Ver catálogo completo")
        print("[3] Agregar producto")
        print("[4] Actualizar producto")
        print("[5] Eliminar producto")
        print("[6] Crear pedido")
        print("[7] Procesar pedido")
        print("[8] Ver pedidos pendientes")
        print("[9] Historial de búsquedas")
        print("[10] Ver categorías")
        print("[0] Salir")
        print("="*50)
        
        option = input("Opción: ").strip()
        
        if option == "1":
            print("\n--- BUSCAR PRODUCTO ---")
            code = input("Código: ").strip().upper()
            store.search_product(code)
            input("\nPresione Enter para continuar...")
        
        elif option == "2":
            print("\n--- CATÁLOGO DE PRODUCTOS ---")
            store.list_products()
            input("\nPresione Enter para continuar...")
        
        elif option == "3":
            print("\n--- AGREGAR PRODUCTO ---")
            code = input("Código: ").strip().upper()
            name = input("Nombre: ").strip()
            try:
                price = float(input("Precio: "))
                stock = int(input("Stock: "))
                category = input("Categoría: ").strip()
                store.add_product(code, name, price, stock, category)
            except ValueError:
                print("Error: precio o stock inválido")
            input("\nPresione Enter para continuar...")
        
        elif option == "4":
            print("\n--- ACTUALIZAR PRODUCTO ---")
            code = input("Código: ").strip().upper()
            price_input = input("Nuevo precio (Enter para omitir): ").strip()
            stock_input = input("Nuevo stock (Enter para omitir): ").strip()
            try:
                new_price = float(price_input) if price_input else None
                new_stock = int(stock_input) if stock_input else None
                store.update_product(code, new_price, new_stock)
            except ValueError:
                print("Error: valor inválido")
            input("\nPresione Enter para continuar...")
        
        elif option == "5":
            print("\n--- ELIMINAR PRODUCTO ---")
            code = input("Código: ").strip().upper()
            confirm = input("¿Confirmar eliminación? (S/N): ").strip().upper()
            if confirm == 'S':
                store.delete_product(code)
            else:
                print("Operación cancelada")
            input("\nPresione Enter para continuar...")
        
        elif option == "6":
            print("\n--- CREAR PEDIDO ---")
            customer = input("Cliente: ").strip()
            codes_input = input("Códigos (separados por coma): ").strip().upper()
            codes = [c.strip() for c in codes_input.split(",")]
            store.create_order(customer, codes)
            input("\nPresione Enter para continuar...")
        
        elif option == "7":
            print("\n--- PROCESAR PEDIDO ---")
            store.process_next_order()
            input("\nPresione Enter para continuar...")
        
        elif option == "8":
            print("\n--- PEDIDOS PENDIENTES ---")
            store.view_pending_orders()
            input("\nPresione Enter para continuar...")
        
        elif option == "9":
            print("\n--- HISTORIAL DE BÚSQUEDAS ---")
            store.view_history_list()
            input("\nPresione Enter para continuar...")
        
        elif option == "10":
            print("\n--- CATEGORÍAS ---")
            store.show_categories()
            input("\nPresione Enter para continuar...")
        
        elif option == "0":
            print("\nSistema cerrado")
            break
        
        else:
            print("\nOpción inválida")
            input("Presione Enter para continuar...")


if __name__ == "__main__":
    main_menu()