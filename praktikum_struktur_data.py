"""
PRAKTIKUM STRUKTUR DATA PYTHON
File ini berisi implementasi lengkap semua struktur data untuk dipraktekkan
Waktu: 2 Jam
"""

print("=" * 60)
print("PRAKTIKUM STRUKTUR DATA PYTHON".center(60))
print("=" * 60)

# ============================================================================
# 1. ARRAY (LIST)
# ============================================================================
print("\n" + "=" * 60)
print("1. ARRAY".center(60))
print("=" * 60)

# Contoh dasar
nilai_siswa = [85, 90, 78, 92, 88]
print(f"Nilai siswa: {nilai_siswa}")
print(f"Siswa pertama: {nilai_siswa[0]}")
print(f"Siswa terakhir: {nilai_siswa[-1]}")
print(f"Jumlah siswa: {len(nilai_siswa)}")
print(f"Rata-rata: {sum(nilai_siswa) / len(nilai_siswa):.2f}")

# Operasi array
nilai_siswa.append(95)
print(f"Setelah append(95): {nilai_siswa}")
nilai_siswa.insert(0, 80)
print(f"Setelah insert(0, 80): {nilai_siswa}")
nilai_siswa.remove(78)
print(f"Setelah remove(78): {nilai_siswa}")

# ============================================================================
# 2. LINKED LIST
# ============================================================================
print("\n" + "=" * 60)
print("2. LINKED LIST".center(60))
print("=" * 60)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def delete(self, key):
        current = self.head
        
        if current and current.data == key:
            self.head = current.next
            return
        
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        
        if current:
            prev.next = current.next
    
    def print_list(self):
        current = self.head
        result = []
        while current:
            result.append(str(current.data))
            current = current.next
        print(" -> ".join(result) + " -> None")
    
    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

# Test Linked List
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.prepend(5)
print("Linked List:")
ll.print_list()

ll.delete(20)
print("Setelah delete(20):")
ll.print_list()

print(f"Search 30: {ll.search(30)}")
print(f"Search 100: {ll.search(100)}")

# ============================================================================
# 3. ARRAY MULTIDIMENSI
# ============================================================================
print("\n" + "=" * 60)
print("3. ARRAY MULTIDIMENSI".center(60))
print("=" * 60)

# Matrix 3x3
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrix 3x3:")
for row in matrix:
    print(row)

print(f"\nElemen [1][2]: {matrix[1][2]}")

# Contoh praktis: Nilai siswa per pelajaran
print("\nNilai Siswa (Baris=Siswa, Kolom=Pelajaran):")
nilai_pelajaran = [
    [85, 90, 78],  # Siswa 1: Math, Fisika, Kimia
    [92, 88, 95],  # Siswa 2
    [76, 82, 88]   # Siswa 3
]

nama_siswa = ["Andi", "Budi", "Citra"]
nama_pelajaran = ["Math", "Fisika", "Kimia"]

print(f"\n{'Siswa':<10}", end="")
for pelajaran in nama_pelajaran:
    print(f"{pelajaran:>8}", end="")
print(f"{'Rata-rata':>12}")

for i, nama in enumerate(nama_siswa):
    print(f"{nama:<10}", end="")
    for nilai in nilai_pelajaran[i]:
        print(f"{nilai:>8}", end="")
    rata = sum(nilai_pelajaran[i]) / len(nilai_pelajaran[i])
    print(f"{rata:>12.2f}")

# ============================================================================
# 4. STACK
# ============================================================================
print("\n" + "=" * 60)
print("4. STACK (LIFO - Last In First Out)".center(60))
print("=" * 60)

class Stack:
    def __init__(self):
        self.items = []
    
    def push(self, item):
        self.items.append(item)
        print(f"Push: {item}")
    
    def pop(self):
        if not self.is_empty():
            item = self.items.pop()
            print(f"Pop: {item}")
            return item
        return None
    
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def display(self):
        print(f"Stack: {self.items}")

# Test Stack
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
stack.display()
stack.pop()
stack.pop()
stack.display()
print(f"Peek: {stack.peek()}")
print(f"Size: {stack.size()}")

# Aplikasi: Reverse String
print("\n--- Aplikasi: Reverse String ---")
def reverse_string(text):
    stack = Stack()
    for char in text:
        stack.push(char)
    
    result = ""
    while not stack.is_empty():
        result += stack.pop()
    return result

original = "PYTHON"
reversed_text = reverse_string(original)
print(f"Original: {original}")
print(f"Reversed: {reversed_text}")

# Aplikasi: Cek Kurung Seimbang
print("\n--- Aplikasi: Cek Kurung Seimbang ---")
def cek_kurung(text):
    stack = Stack()
    pasangan = {'(': ')', '[': ']', '{': '}'}
    
    for char in text:
        if char in pasangan:
            stack.push(char)
        elif char in pasangan.values():
            if stack.is_empty():
                return False
            if pasangan[stack.pop()] != char:
                return False
    
    return stack.is_empty()

test_cases = ["({[]})", "({[})", "((()))", "([)]"]
for case in test_cases:
    result = "✓ Valid" if cek_kurung(case) else "✗ Invalid"
    print(f"{case:15} -> {result}")

# ============================================================================
# 5. QUEUE
# ============================================================================
print("\n" + "=" * 60)
print("5. QUEUE (FIFO - First In First Out)".center(60))
print("=" * 60)

class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        self.items.append(item)
        print(f"Enqueue: {item}")
    
    def dequeue(self):
        if not self.is_empty():
            item = self.items.pop(0)
            print(f"Dequeue: {item}")
            return item
        return None
    
    def front(self):
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        return len(self.items) == 0
    
    def size(self):
        return len(self.items)
    
    def display(self):
        print(f"Queue: {self.items}")

# Test Queue
queue = Queue()
queue.enqueue("Andi")
queue.enqueue("Budi")
queue.enqueue("Citra")
queue.display()
queue.dequeue()
queue.display()
print(f"Front: {queue.front()}")
print(f"Size: {queue.size()}")

# Aplikasi: Simulasi Antrian Bank
print("\n--- Aplikasi: Antrian Bank ---")
antrian_bank = Queue()
print("Customer datang:")
antrian_bank.enqueue("Customer 1")
antrian_bank.enqueue("Customer 2")
antrian_bank.enqueue("Customer 3")

print("\nProses pelayanan:")
while not antrian_bank.is_empty():
    customer = antrian_bank.dequeue()
    print(f"Melayani: {customer}")

# ============================================================================
# 6. POINTER & RECORD
# ============================================================================
print("\n" + "=" * 60)
print("6. POINTER & RECORD".center(60))
print("=" * 60)

# Demonstrasi pointer (reference)
print("--- Pointer/Reference ---")
a = [1, 2, 3]
b = a  # b adalah reference ke list yang sama
print(f"a = {a}")
print(f"b = {b}")

b.append(4)
print(f"\nSetelah b.append(4):")
print(f"a = {a}")  # a juga berubah!
print(f"b = {b}")

# Copy terpisah
import copy
c = copy.deepcopy(a)
c.append(5)
print(f"\nSetelah c.append(5) dengan deepcopy:")
print(f"a = {a}")  # a tidak berubah
print(f"c = {c}")

# Record menggunakan Class
print("\n--- Record (Class) ---")
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk
    
    def __str__(self):
        return f"NIM: {self.nim}, Nama: {self.nama}, Jurusan: {self.jurusan}, IPK: {self.ipk}"
    
    def lulus(self):
        return self.ipk >= 2.75

# Buat beberapa record mahasiswa
mhs1 = Mahasiswa("001", "Andi", "Informatika", 3.75)
mhs2 = Mahasiswa("002", "Budi", "Sistem Informasi", 3.50)
mhs3 = Mahasiswa("003", "Citra", "Teknik Komputer", 2.50)

daftar_mhs = [mhs1, mhs2, mhs3]

print("\nDaftar Mahasiswa:")
for mhs in daftar_mhs:
    status = "LULUS" if mhs.lulus() else "TIDAK LULUS"
    print(f"{mhs} -> {status}")

# ============================================================================
# 7. SINGLE LINKED LIST (Implementasi Lengkap)
# ============================================================================
print("\n" + "=" * 60)
print("7. SINGLE LINKED LIST (Lengkap)".center(60))
print("=" * 60)

class SingleLinkedList:
    def __init__(self):
        self.head = None
    
    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    
    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def insert_after(self, prev_data, data):
        current = self.head
        while current and current.data != prev_data:
            current = current.next
        
        if current:
            new_node = Node(data)
            new_node.next = current.next
            current.next = new_node
    
    def delete(self, key):
        current = self.head
        
        if current and current.data == key:
            self.head = current.next
            return
        
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        
        if current:
            prev.next = current.next
    
    def search(self, key):
        current = self.head
        position = 0
        while current:
            if current.data == key:
                return position
            current = current.next
            position += 1
        return -1
    
    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count
    
    def print_list(self):
        current = self.head
        result = []
        while current:
            result.append(str(current.data))
            current = current.next
        print(" -> ".join(result) + " -> None")

# Test Single Linked List
sll = SingleLinkedList()
print("Insert at end: 10, 20, 30")
sll.insert_at_end(10)
sll.insert_at_end(20)
sll.insert_at_end(30)
sll.print_list()

print("\nInsert at beginning: 5")
sll.insert_at_beginning(5)
sll.print_list()

print("\nInsert 25 after 20")
sll.insert_after(20, 25)
sll.print_list()

print(f"\nLength: {sll.length()}")
print(f"Search 25: Position {sll.search(25)}")

print("\nDelete 20")
sll.delete(20)
sll.print_list()

# ============================================================================
# 8. MULTIARY TREE
# ============================================================================
print("\n" + "=" * 60)
print("8. MULTIARY TREE".center(60))
print("=" * 60)

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
    
    def add_child(self, child_node):
        self.children.append(child_node)
    
    def print_tree(self, level=0):
        print("  " * level + "└─ " + str(self.data))
        for child in self.children:
            child.print_tree(level + 1)

# Contoh: Struktur Organisasi
print("Struktur Organisasi:")
ceo = TreeNode("CEO")

cto = TreeNode("CTO")
cfo = TreeNode("CFO")
cmo = TreeNode("CMO")

ceo.add_child(cto)
ceo.add_child(cfo)
ceo.add_child(cmo)

dev_manager = TreeNode("Dev Manager")
qa_manager = TreeNode("QA Manager")
cto.add_child(dev_manager)
cto.add_child(qa_manager)

dev1 = TreeNode("Developer 1")
dev2 = TreeNode("Developer 2")
dev_manager.add_child(dev1)
dev_manager.add_child(dev2)

ceo.print_tree()

# Traversal
def count_nodes(node):
    if not node:
        return 0
    count = 1
    for child in node.children:
        count += count_nodes(child)
    return count

def find_height(node):
    if not node or not node.children:
        return 0
    return 1 + max([find_height(child) for child in node.children])

print(f"\nTotal nodes: {count_nodes(ceo)}")
print(f"Tree height: {find_height(ceo)}")

# ============================================================================
# 9. B-TREE (Konseptual)
# ============================================================================
print("\n" + "=" * 60)
print("9. B-TREE (Simplified)".center(60))
print("=" * 60)

class BTreeNode:
    def __init__(self, leaf=True):
        self.keys = []
        self.children = []
        self.leaf = leaf
    
    def search(self, key):
        i = 0
        while i < len(self.keys) and key > self.keys[i]:
            i += 1
        
        if i < len(self.keys) and key == self.keys[i]:
            return True
        
        if self.leaf:
            return False
        
        return self.children[i].search(key)

# Contoh B-Tree sederhana (Manual construction)
print("B-Tree Structure (Order 3):")
print("""
         [10, 20]
        /    |    \\
    [5,7] [12,15] [25,30]
""")

root = BTreeNode(leaf=False)
root.keys = [10, 20]

child1 = BTreeNode()
child1.keys = [5, 7]

child2 = BTreeNode()
child2.keys = [12, 15]

child3 = BTreeNode()
child3.keys = [25, 30]

root.children = [child1, child2, child3]

# Test search
test_keys = [7, 15, 25, 100]
print("\nSearch Test:")
for key in test_keys:
    result = "Found ✓" if root.search(key) else "Not Found ✗"
    print(f"Search {key}: {result}")

# ============================================================================
# 10. GRAPH
# ============================================================================
print("\n" + "=" * 60)
print("10. GRAPH".center(60))
print("=" * 60)

class Graph:
    def __init__(self):
        self.graph = {}
    
    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []
    
    def add_edge(self, v1, v2, directed=False):
        if v1 not in self.graph:
            self.add_vertex(v1)
        if v2 not in self.graph:
            self.add_vertex(v2)
        
        self.graph[v1].append(v2)
        if not directed:
            self.graph[v2].append(v1)
    
    def print_graph(self):
        for vertex in self.graph:
            print(f"{vertex} -> {self.graph[vertex]}")
    
    def bfs(self, start):
        from collections import deque
        visited = set()
        queue = deque([start])
        visited.add(start)
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            for neighbor in self.graph[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return result
    
    def dfs(self, start, visited=None):
        if visited is None:
            visited = set()
        
        visited.add(start)
        result = [start]
        
        for neighbor in self.graph[start]:
            if neighbor not in visited:
                result.extend(self.dfs(neighbor, visited))
        
        return result

# Test Graph
g = Graph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")
g.add_edge("D", "E")

print("Graph:")
g.print_graph()

print(f"\nBFS from A: {g.bfs('A')}")
print(f"DFS from A: {g.dfs('A')}")

# ============================================================================
# 11. ADJACENCY MATRIX
# ============================================================================
print("\n" + "=" * 60)
print("11. ADJACENCY MATRIX".center(60))
print("=" * 60)

class GraphMatrix:
    def __init__(self, vertices):
        self.V = vertices
        self.matrix = [[0] * vertices for _ in range(vertices)]
        self.vertex_labels = {}
        self.label_to_index = {}
    
    def add_vertex_label(self, index, label):
        self.vertex_labels[index] = label
        self.label_to_index[label] = index
    
    def add_edge(self, v1, v2, weight=1, directed=False):
        self.matrix[v1][v2] = weight
        if not directed:
            self.matrix[v2][v1] = weight
    
    def print_matrix(self):
        print("\nAdjacency Matrix:")
        if self.vertex_labels:
            print("    ", end="")
            for i in range(self.V):
                label = self.vertex_labels.get(i, str(i))
                print(f"{label:3}", end=" ")
            print()
        
        for i in range(self.V):
            if self.vertex_labels:
                label = self.vertex_labels.get(i, str(i))
                print(f"{label:3}:", end=" ")
            for j in range(self.V):
                print(f"{self.matrix[i][j]:3}", end=" ")
            print()
    
    def get_neighbors(self, vertex):
        neighbors = []
        for i in range(self.V):
            if self.matrix[vertex][i] > 0:
                label = self.vertex_labels.get(i, str(i))
                neighbors.append(label)
        return neighbors

# Test Adjacency Matrix
g_matrix = GraphMatrix(4)
g_matrix.add_vertex_label(0, "A")
g_matrix.add_vertex_label(1, "B")
g_matrix.add_vertex_label(2, "C")
g_matrix.add_vertex_label(3, "D")

g_matrix.add_edge(0, 1, 5)  # A-B weight 5
g_matrix.add_edge(0, 2, 3)  # A-C weight 3
g_matrix.add_edge(1, 3, 2)  # B-D weight 2
g_matrix.add_edge(2, 3, 4)  # C-D weight 4

g_matrix.print_matrix()

print(f"\nNeighbors of A: {g_matrix.get_neighbors(0)}")
print(f"Neighbors of D: {g_matrix.get_neighbors(3)}")

# ============================================================================
# 12. ADJACENCY LIST
# ============================================================================
print("\n" + "=" * 60)
print("12. ADJACENCY LIST".center(60))
print("=" * 60)

class GraphList:
    def __init__(self):
        self.graph = {}
    
    def add_vertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []
    
    def add_edge(self, v1, v2, weight=1, directed=False):
        if v1 not in self.graph:
            self.add_vertex(v1)
        if v2 not in self.graph:
            self.add_vertex(v2)
        
        self.graph[v1].append((v2, weight))
        if not directed:
            self.graph[v2].append((v1, weight))
    
    def print_graph(self):
        print("\nAdjacency List:")
        for vertex in self.graph:
            neighbors = ", ".join([f"{v}(w:{w})" for v, w in self.graph[vertex]])
            print(f"{vertex} -> [{neighbors}]")
    
    def get_neighbors(self, vertex):
        return [v for v, w in self.graph.get(vertex, [])]
    
    def get_edge_weight(self, v1, v2):
        for neighbor, weight in self.graph.get(v1, []):
            if neighbor == v2:
                return weight
        return None

# Test Adjacency List (graph yang sama)
g_list = GraphList()
g_list.add_edge("A", "B", 5)
g_list.add_edge("A", "C", 3)
g_list.add_edge("B", "D", 2)
g_list.add_edge("C", "D", 4)

g_list.print_graph()

print(f"\nNeighbors of A: {g_list.get_neighbors('A')}")
print(f"Weight A->B: {g_list.get_edge_weight('A', 'B')}")
print(f"Weight C->D: {g_list.get_edge_weight('C', 'D')}")

# ============================================================================
# LATIHAN TAMBAHAN
# ============================================================================
print("\n" + "=" * 60)
print("LATIHAN TAMBAHAN".center(60))
print("=" * 60)

# Latihan 1: Find Path in Graph
print("\n--- Find Path in Graph ---")
def find_path_bfs(graph, start, end):
    from collections import deque
    queue = deque([(start, [start])])
    visited = set([start])
    
    while queue:
        vertex, path = queue.popleft()
        
        if vertex == end:
            return path
        
        for neighbor in graph.graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
    
    return None

path = find_path_bfs(g, "A", "E")
if path:
    print(f"Path from A to E: {' -> '.join(path)}")

# Latihan 2: Detect Cycle in Linked List
print("\n--- Detect Cycle in Linked List ---")
def has_cycle(linked_list):
    slow = linked_list.head
    fast = linked_list.head
    
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        
        if slow == fast:
            return True
    
    return False

# Create list without cycle
ll_no_cycle = LinkedList()
ll_no_cycle.append(1)
ll_no_cycle.append(2)
ll_no_cycle.append(3)
print(f"Has cycle: {has_cycle(ll_no_cycle)}")

# Latihan 3: Level Order Traversal of Tree
print("\n--- Level Order Traversal ---")
def level_order_traversal(root):
    from collections import deque
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        level_size = len(queue)
        level = []
        
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.data)
            
            for child in node.children:
                queue.append(child)
        
        result.append(level)
    
    return result

levels = level_order_traversal(ceo)
print("Tree by levels:")
for i, level in enumerate(levels):
    print(f"Level {i}: {level}")

# ============================================================================
# KESIMPULAN
# ============================================================================
print("\n" + "=" * 60)
print("SELESAI!".center(60))
print("=" * 60)
print("""
Selamat! Anda telah mempelajari:
✓ Array & Linked List
✓ Array Multidimensi
✓ Stack & Queue
✓ Pointer & Record
✓ Single Linked List
✓ Multiary Tree & B-Tree
✓ Graph, Adjacency Matrix, & Adjacency List

Latihan lebih lanjut:
1. Modifikasi kode yang sudah ada
2. Tambahkan fitur baru
3. Coba buat aplikasi sederhana menggunakan struktur data ini

Happy Coding! 🚀
""")
