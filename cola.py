"""
Implementación de Queue (Cola)
Basado en: https://www.w3schools.com/dsa/dsa_data_queues.php
"""


class Queue:
    """
    Cola FIFO (First In, First Out).
    El primer elemento que entra es el primero que sale.
    Ideal para procesar pedidos en orden.
    """
    
    def __init__(self):
        """Inicializa una cola vacía usando una lista de Python"""
        self.items = []
    
    def enqueue(self, item):
        """
        Agrega un elemento al final de la cola.
        Operación: O(1)
        """
        self.items.append(item)
    
    def dequeue(self):
        """
        Elimina y retorna el primer elemento de la cola.
        Si la cola está vacía, retorna None.
        Operación: O(n) por el pop(0), pero acceptable para este caso
        """
        if not self.is_empty():
            return self.items.pop(0)
        return None
    
    def front(self):
        """
        Retorna el primer elemento sin eliminarlo.
        Útil para ver qué pedido se procesará a continuación.
        """
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        """Verifica si la cola está vacía"""
        return len(self.items) == 0
    
    def size(self):
        """Retorna la cantidad de elementos en la cola"""
        return len(self.items)
    
    def display(self):
        """Muestra todos los elementos de la cola"""
        if self.is_empty():
            print("  (Cola vacía)")
        else:
            for i, item in enumerate(self.items, 1):
                print(f"  {i}. {item}")
    
    def __str__(self):
        """Representación en string de la cola"""
        return f"Queue({self.size()} elementos)"


# Prueba del módulo si se ejecuta directamente
if __name__ == "__main__":
    print("=== Prueba de Cola ===\n")
    
    queue = Queue()
    
    # Encolar elementos
    print("Encolando elementos...")
    queue.enqueue("Pedido #1")
    queue.enqueue("Pedido #2")
    queue.enqueue("Pedido #3")
    
    print(f"Tamaño de la cola: {queue.size()}")
    print(f"Elemento al frente: {queue.front()}")
    
    # Desencolar elementos
    print("\nDesencolando elementos...")
    print(f"Desencolado: {queue.dequeue()}")
    print(f"Desencolado: {queue.dequeue()}")
    
    print(f"\nTamaño de la cola: {queue.size()}")
    print(f"Elemento al frente: {queue.front()}")
    
    # Mostrar cola
    print("\nContenido de la cola:")
    queue.display()