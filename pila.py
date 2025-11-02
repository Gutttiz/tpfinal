"""
Implementación de Stack (Pila)
Basado en: https://www.w3schools.com/dsa/dsa_data_stacks.php
"""


class Stack:
    """
    Pila LIFO (Last In, First Out).
    El último elemento que entra es el primero que sale.
    Usado para mantener historial de productos vistos.
    """
    
    def __init__(self):
        """Inicializa una pila vacía usando una lista de Python"""
        self.items = []
    
    def push(self, item):
        """
        Agrega un elemento al tope de la pila.
        Operación: O(1)
        """
        self.items.append(item)
    
    def pop(self):
        """
        Elimina y retorna el elemento del tope de la pila.
        Si la pila está vacía, retorna None.
        Operación: O(1)
        """
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """
        Retorna el elemento del tope sin eliminarlo.
        Útil para ver el último producto visto.
        """
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """Verifica si la pila está vacía"""
        return len(self.items) == 0
    
    def size(self):
        """Retorna la cantidad de elementos en la pila"""
        return len(self.items)
    
    def display(self):
        """Muestra todos los elementos de la pila (del más reciente al más antiguo)"""
        if self.is_empty():
            print("  (Historial vacío)")
        else:
            print("  (Más reciente primero)")
            for i in range(len(self.items) - 1, -1, -1):
                print(f"  {len(self.items) - i}. {self.items[i]}")
    
    def __str__(self):
        """Representación en string de la pila"""
        return f"Stack({self.size()} elementos)"


# Prueba del módulo si se ejecuta directamente
if __name__ == "__main__":
    print("=== Prueba de Pila ===\n")
    
    stack = Stack()
    
    # Apilar elementos
    print("Apilando elementos...")
    stack.push("Batman: Año Uno")
    stack.push("Superman: Red Son")
    stack.push("Spider-Man")
    
    print(f"Tamaño de la pila: {stack.size()}")
    print(f"Elemento en el tope: {stack.peek()}")
    
    # Desapilar elementos
    print("\nDesapilando elementos...")
    print(f"Desapilado: {stack.pop()}")
    print(f"Desapilado: {stack.pop()}")
    
    print(f"\nTamaño de la pila: {stack.size()}")
    print(f"Elemento en el tope: {stack.peek()}")
    
    # Mostrar pila
    print("\nContenido de la pila:")
    stack.display()