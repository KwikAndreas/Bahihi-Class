# 📚 Materi Struktur Data Python (2 Jam)

**Tujuan Pembelajaran:** Memahami dan mempraktekkan struktur data fundamental dalam Python

---

## 📋 Daftar Isi

1. [Array](#1-array)
2. [Linked List](#2-linked-list)
3. [Array Multidimensi](#3-array-multidimensi)
4. [Stack (Tumpukan)](#4-stack-tumpukan)
5. [Queue (Antrian)](#5-queue-antrian)
6. [Pointer & Record](#6-pointer--record)
7. [Single Linked List](#7-single-linked-list)
8. [Multiary Tree](#8-multiary-tree)
9. [B-Tree](#9-b-tree)
10. [Graph](#10-graph)
11. [Adjacency Matrix](#11-adjacency-matrix)
12. [Adjacency List](#12-adjacency-list)

---

## 1. Array

### 🎯 Konsep Dasar

**Array** adalah kumpulan elemen dengan tipe data sama yang disimpan secara berurutan di memori.

### 📖 Penjelasan Sederhana

Bayangkan array seperti **deretan loker** yang berurutan. Setiap loker punya nomor (index) mulai dari 0.

### 💻 Implementasi Python

```python
# Membuat array (dalam Python menggunakan list)
nilai_siswa = [85, 90, 78, 92, 88]

# Akses elemen
print(nilai_siswa[0])  # Output: 85 (elemen pertama)
print(nilai_siswa[2])  # Output: 78 (elemen ketiga)

# Mengubah nilai
nilai_siswa[1] = 95
print(nilai_siswa)  # Output: [85, 95, 78, 92, 88]

# Menambah elemen
nilai_siswa.append(87)

# Menghapus elemen
nilai_siswa.remove(78)

# Panjang array
print(len(nilai_siswa))
```

### ⚡ Kelebihan & Kekurangan

- ✅ Akses cepat dengan index: O(1)
- ✅ Mudah digunakan
- ❌ Ukuran tetap (dalam bahasa lain)
- ❌ Insert/delete di tengah lambat: O(n)

---

## 2. Linked List

### 🎯 Konsep Dasar

**Linked List** adalah struktur data yang terdiri dari node-node yang saling terhubung melalui pointer/reference.

### 📖 Penjelasan Sederhana

Bayangkan seperti **rantai kertas** di dekorasi. Setiap kertas (node) dipegang oleh kertas sebelumnya.

### 💻 Implementasi Python

```python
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

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Contoh penggunaan
ll = LinkedList()
ll.append(10)
ll.append(20)
ll.append(30)
ll.print_list()  # Output: 10 -> 20 -> 30 -> None
```

### ⚡ Kelebihan & Kekurangan

- ✅ Insert/delete efisien: O(1) jika tahu posisinya
- ✅ Ukuran dinamis
- ❌ Akses elemen lambat: O(n)
- ❌ Butuh memori ekstra untuk pointer

---

## 3. Array Multidimensi

### 🎯 Konsep Dasar

**Array 2D/3D** adalah array yang berisi array lain, membentuk struktur seperti tabel atau kubus.

### 📖 Penjelasan Sederhana

Seperti **papan catur** (2D) atau **rubik** (3D) - ada baris dan kolom.

### 💻 Implementasi Python

```python
# Array 2D (Matrix)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Akses elemen
print(matrix[0][0])  # Output: 1
print(matrix[1][2])  # Output: 6

# Iterasi
for baris in matrix:
    for elemen in baris:
        print(elemen, end=" ")
    print()

# Array 3D
array_3d = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
]
print(array_3d[0][1][0])  # Output: 3
```

### 🎯 Contoh Praktis

```python
# Nilai siswa per mata pelajaran
# Baris = siswa, Kolom = mata pelajaran
nilai = [
    [85, 90, 78],  # Siswa 1
    [92, 88, 95],  # Siswa 2
    [76, 82, 88]   # Siswa 3
]

# Hitung rata-rata siswa 1
rata_rata = sum(nilai[0]) / len(nilai[0])
print(f"Rata-rata siswa 1: {rata_rata}")
```

---

## 4. Stack (Tumpukan)

### 🎯 Konsep Dasar

**Stack** mengikuti prinsip **LIFO** (Last In First Out) - yang terakhir masuk, pertama keluar.

### 📖 Penjelasan Sederhana

Seperti **tumpukan piring** - piring teratas yang pertama diambil.

### 💻 Implementasi Python

```python
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        """Menambah item ke atas stack"""
        self.items.append(item)

    def pop(self):
        """Mengambil item dari atas stack"""
        if not self.is_empty():
            return self.items.pop()
        return None

    def peek(self):
        """Melihat item teratas tanpa menghapus"""
        if not self.is_empty():
            return self.items[-1]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

# Contoh penggunaan
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)

print(stack.pop())   # Output: 3
print(stack.peek())  # Output: 2
```

### 🎯 Contoh Praktis: Cek Kurung Seimbang

```python
def cek_kurung(text):
    stack = Stack()
    pasangan = {'(': ')', '[': ']', '{': '}'}

    for char in text:
        if char in pasangan:
            stack.push(char)
        elif char in pasangan.values():
            if stack.is_empty() or pasangan[stack.pop()] != char:
                return False

    return stack.is_empty()

print(cek_kurung("({[]})"))  # True
print(cek_kurung("({[})"))   # False
```

---

## 5. Queue (Antrian)

### 🎯 Konsep Dasar

**Queue** mengikuti prinsip **FIFO** (First In First Out) - yang pertama masuk, pertama keluar.

### 📖 Penjelasan Sederhana

Seperti **antrian di kasir** - orang pertama datang, pertama dilayani.

### 💻 Implementasi Python

```python
class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Menambah item ke belakang queue"""
        self.items.append(item)

    def dequeue(self):
        """Mengambil item dari depan queue"""
        if not self.is_empty():
            return self.items.pop(0)
        return None

    def front(self):
        """Melihat item terdepan"""
        if not self.is_empty():
            return self.items[0]
        return None

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

# Contoh penggunaan
queue = Queue()
queue.enqueue("Andi")
queue.enqueue("Budi")
queue.enqueue("Citra")

print(queue.dequeue())  # Output: Andi
print(queue.front())    # Output: Budi
```

### 🎯 Contoh Praktis: Simulasi Antrian

```python
antrian_bank = Queue()

# Customer datang
antrian_bank.enqueue("Customer 1")
antrian_bank.enqueue("Customer 2")
antrian_bank.enqueue("Customer 3")

# Proses pelayanan
while not antrian_bank.is_empty():
    customer = antrian_bank.dequeue()
    print(f"Melayani: {customer}")
```

---

## 6. Pointer & Record

### 🎯 Konsep Dasar

- **Pointer**: Variabel yang menyimpan alamat memori objek lain
- **Record**: Struktur data yang mengelompokkan data berbeda tipe

### 📖 Penjelasan Sederhana

- **Pointer**: Seperti **alamat rumah** - bukan rumahnya, tapi petunjuk ke rumah
- **Record**: Seperti **KTP** - ada nama, alamat, tanggal lahir, dll

### 💻 Implementasi Python

```python
# Di Python, semua variabel adalah reference (pointer)
a = [1, 2, 3]
b = a  # b adalah pointer ke list yang sama dengan a

b.append(4)
print(a)  # Output: [1, 2, 3, 4] - a juga berubah!

# Untuk copy terpisah
import copy
c = copy.deepcopy(a)
c.append(5)
print(a)  # Output: [1, 2, 3, 4] - a tidak berubah

# Record menggunakan dictionary atau class
# Dengan Dictionary
mahasiswa_dict = {
    "nim": "001",
    "nama": "Andi",
    "jurusan": "Informatika",
    "ipk": 3.75
}

# Dengan Class (lebih terstruktur)
class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk

    def __str__(self):
        return f"{self.nama} ({self.nim}) - IPK: {self.ipk}"

mhs = Mahasiswa("001", "Andi", "Informatika", 3.75)
print(mhs)
```

---

## 7. Single Linked List

### 🎯 Konsep Dasar

Linked List dengan pointer satu arah - setiap node hanya tahu node berikutnya.

### 📖 Penjelasan Sederhana

Seperti **kereta api** - setiap gerbong tahu gerbong di depannya, tapi tidak tahu yang di belakang.

### 💻 Implementasi Lengkap

```python
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SingleLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        """Insert di awal"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        """Insert di akhir"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete(self, key):
        """Hapus node dengan nilai tertentu"""
        current = self.head

        # Jika head yang dihapus
        if current and current.data == key:
            self.head = current.next
            return

        # Cari node yang akan dihapus
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        # Jika tidak ditemukan
        if not current:
            return

        # Hapus node
        prev.next = current.next

    def search(self, key):
        """Cari node"""
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Contoh penggunaan
sll = SingleLinkedList()
sll.insert_at_end(10)
sll.insert_at_end(20)
sll.insert_at_beginning(5)
sll.insert_at_end(30)
sll.print_list()  # Output: 5 -> 10 -> 20 -> 30 -> None

sll.delete(20)
sll.print_list()  # Output: 5 -> 10 -> 30 -> None

print(sll.search(10))  # Output: True
```

---

## 8. Multiary Tree

### 🎯 Konsep Dasar

**Multiary Tree** adalah tree di mana setiap node bisa punya **lebih dari 2 anak**.

### 📖 Penjelasan Sederhana

Seperti **struktur organisasi perusahaan** - satu CEO bisa punya banyak manajer, setiap manajer bisa punya banyak staff.

### 💻 Implementasi Python

```python
class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []  # List untuk menyimpan banyak anak

    def add_child(self, child_node):
        self.children.append(child_node)

    def print_tree(self, level=0):
        """Print tree dengan indentasi"""
        print("  " * level + str(self.data))
        for child in self.children:
            child.print_tree(level + 1)

# Contoh: Struktur folder
root = TreeNode("Root")

folder1 = TreeNode("Documents")
folder2 = TreeNode("Pictures")
folder3 = TreeNode("Music")

root.add_child(folder1)
root.add_child(folder2)
root.add_child(folder3)

file1 = TreeNode("report.pdf")
file2 = TreeNode("notes.txt")
folder1.add_child(file1)
folder1.add_child(file2)

photo1 = TreeNode("vacation.jpg")
folder2.add_child(photo1)

root.print_tree()
# Output:
# Root
#   Documents
#     report.pdf
#     notes.txt
#   Pictures
#     vacation.jpg
#   Music
```

### 🎯 Traversal

```python
def traversal_preorder(node):
    """Kunjungi root dulu, baru children"""
    if node:
        print(node.data, end=" ")
        for child in node.children:
            traversal_preorder(child)

def traversal_postorder(node):
    """Kunjungi children dulu, baru root"""
    if node:
        for child in node.children:
            traversal_postorder(child)
        print(node.data, end=" ")

print("\nPreorder:")
traversal_preorder(root)
print("\nPostorder:")
traversal_postorder(root)
```

---

## 9. B-Tree

### 🎯 Konsep Dasar

**B-Tree** adalah self-balancing tree untuk database dan file system. Setiap node bisa punya **banyak keys** dan **banyak children**.

### 📖 Penjelasan Sederhana

Seperti **lemari arsip** dengan banyak laci dan label. Setiap laci punya range nilai tertentu.

### 💻 Implementasi Sederhana (Konseptual)

```python
class BTreeNode:
    def __init__(self, leaf=True):
        self.keys = []          # Daftar keys di node
        self.children = []      # Daftar children
        self.leaf = leaf        # True jika leaf node

    def search(self, key):
        """Cari key di tree"""
        i = 0
        while i < len(self.keys) and key > self.keys[i]:
            i += 1

        if i < len(self.keys) and key == self.keys[i]:
            return True

        if self.leaf:
            return False

        return self.children[i].search(key)

class BTree:
    def __init__(self, t):
        self.root = BTreeNode()
        self.t = t  # Minimum degree (order)

    def search(self, key):
        return self.root.search(key) if self.root else False

# Contoh konseptual - implementasi penuh B-Tree cukup kompleks
btree = BTree(3)  # B-Tree dengan order 3
```

### 📊 Karakteristik B-Tree

```
Contoh B-Tree Order 3:
           [10, 20]
          /    |    \
      [5,7]  [12,15] [25,30]
```

- Setiap node punya minimal t-1 keys dan maksimal 2t-1 keys
- Setiap node (kecuali root) punya minimal t children
- Semua leaf di level yang sama
- Keys di node terurut ascending

### 🎯 Kegunaan

- Database indexing
- File systems
- Ketika data tidak muat di memory

---

## 10. Graph

### 🎯 Konsep Dasar

**Graph** adalah struktur data yang terdiri dari **vertices (node)** dan **edges (penghubung)**.

### 📖 Penjelasan Sederhana

Seperti **peta kota** - kota adalah vertex, jalan adalah edge.

### 💻 Implementasi Dasar

```python
class Graph:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        """Tambah vertex"""
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2, directed=False):
        """Tambah edge antara v1 dan v2"""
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

# Contoh: Jaringan pertemanan
g = Graph()
g.add_edge("Andi", "Budi")
g.add_edge("Andi", "Citra")
g.add_edge("Budi", "Deni")
g.add_edge("Citra", "Deni")

g.print_graph()
# Output:
# Andi -> ['Budi', 'Citra']
# Budi -> ['Andi', 'Deni']
# Citra -> ['Andi', 'Deni']
# Deni -> ['Budi', 'Citra']
```

### 🎯 Graph Traversal: BFS & DFS

```python
from collections import deque

def bfs(graph, start):
    """Breadth-First Search"""
    visited = set()
    queue = deque([start])
    visited.add(start)
    result = []

    while queue:
        vertex = queue.popleft()
        result.append(vertex)

        for neighbor in graph.graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result

def dfs(graph, start, visited=None):
    """Depth-First Search"""
    if visited is None:
        visited = set()

    visited.add(start)
    result = [start]

    for neighbor in graph.graph[start]:
        if neighbor not in visited:
            result.extend(dfs(graph, neighbor, visited))

    return result

# Test traversal
print("BFS:", bfs(g, "Andi"))
print("DFS:", dfs(g, "Andi"))
```

---

## 11. Adjacency Matrix

### 🎯 Konsep Dasar

**Adjacency Matrix** merepresentasikan graph menggunakan **matrix 2D**. Jika ada edge dari vertex i ke j, maka matrix[i][j] = 1.

### 📖 Penjelasan Sederhana

Seperti **tabel pertemanan** - baris dan kolom adalah orang, nilai 1 berarti berteman.

### 💻 Implementasi Python

```python
class GraphMatrix:
    def __init__(self, vertices):
        self.V = vertices
        self.matrix = [[0] * vertices for _ in range(vertices)]
        self.vertex_labels = {}
        self.label_to_index = {}

    def add_vertex_label(self, index, label):
        """Beri label ke vertex"""
        self.vertex_labels[index] = label
        self.label_to_index[label] = index

    def add_edge(self, v1, v2, weight=1, directed=False):
        """Tambah edge"""
        self.matrix[v1][v2] = weight
        if not directed:
            self.matrix[v2][v1] = weight

    def print_matrix(self):
        """Print matrix"""
        print("\nAdjacency Matrix:")
        # Print header
        if self.vertex_labels:
            print("    ", end="")
            for i in range(self.V):
                label = self.vertex_labels.get(i, str(i))
                print(f"{label:3}", end=" ")
            print()

        # Print rows
        for i in range(self.V):
            if self.vertex_labels:
                label = self.vertex_labels.get(i, str(i))
                print(f"{label:3}:", end=" ")
            for j in range(self.V):
                print(f"{self.matrix[i][j]:3}", end=" ")
            print()

    def get_neighbors(self, vertex):
        """Dapatkan tetangga vertex"""
        neighbors = []
        for i in range(self.V):
            if self.matrix[vertex][i] > 0:
                neighbors.append(i)
        return neighbors

# Contoh: Graph kota
g_matrix = GraphMatrix(4)
g_matrix.add_vertex_label(0, "A")
g_matrix.add_vertex_label(1, "B")
g_matrix.add_vertex_label(2, "C")
g_matrix.add_vertex_label(3, "D")

g_matrix.add_edge(0, 1, 5)  # A-B jarak 5
g_matrix.add_edge(0, 2, 3)  # A-C jarak 3
g_matrix.add_edge(1, 3, 2)  # B-D jarak 2
g_matrix.add_edge(2, 3, 4)  # C-D jarak 4

g_matrix.print_matrix()
# Output:
#       A   B   C   D
# A :   0   5   3   0
# B :   5   0   0   2
# C :   3   0   0   4
# D :   0   2   4   0
```

### ⚡ Kelebihan & Kekurangan

- ✅ Cek edge cepat: O(1)
- ✅ Cocok untuk dense graph
- ❌ Boros memori: O(V²)
- ❌ Tidak efisien untuk sparse graph

---

## 12. Adjacency List

### 🎯 Konsep Dasar

**Adjacency List** merepresentasikan graph menggunakan **list**. Setiap vertex punya list tetangganya.

### 📖 Penjelasan Sederhana

Seperti **daftar kontak** - setiap orang punya list teman-temannya.

### 💻 Implementasi Python

```python
class GraphList:
    def __init__(self):
        self.graph = {}

    def add_vertex(self, vertex):
        """Tambah vertex"""
        if vertex not in self.graph:
            self.graph[vertex] = []

    def add_edge(self, v1, v2, weight=1, directed=False):
        """Tambah edge dengan weight"""
        if v1 not in self.graph:
            self.add_vertex(v1)
        if v2 not in self.graph:
            self.add_vertex(v2)

        # Simpan sebagai tuple (neighbor, weight)
        self.graph[v1].append((v2, weight))
        if not directed:
            self.graph[v2].append((v1, weight))

    def print_graph(self):
        """Print graph"""
        print("\nAdjacency List:")
        for vertex in self.graph:
            neighbors = ", ".join([f"{v}(w:{w})" for v, w in self.graph[vertex]])
            print(f"{vertex} -> [{neighbors}]")

    def get_neighbors(self, vertex):
        """Dapatkan tetangga vertex"""
        return [v for v, w in self.graph.get(vertex, [])]

    def get_edge_weight(self, v1, v2):
        """Dapatkan weight edge"""
        for neighbor, weight in self.graph.get(v1, []):
            if neighbor == v2:
                return weight
        return None

# Contoh: Graph kota (sama seperti matrix)
g_list = GraphList()
g_list.add_edge("A", "B", 5)
g_list.add_edge("A", "C", 3)
g_list.add_edge("B", "D", 2)
g_list.add_edge("C", "D", 4)

g_list.print_graph()
# Output:
# A -> [B(w:5), C(w:3)]
# B -> [A(w:5), D(w:2)]
# C -> [A(w:3), D(w:4)]
# D -> [B(w:2), C(w:4)]

print("\nTetangga A:", g_list.get_neighbors("A"))
print("Weight A->B:", g_list.get_edge_weight("A", "B"))
```

### ⚡ Kelebihan & Kekurangan

- ✅ Hemat memori: O(V + E)
- ✅ Cocok untuk sparse graph
- ✅ Efisien iterate neighbors
- ❌ Cek edge lebih lambat: O(V)

---

## 📊 Perbandingan Matrix vs List

| Aspek                 | Adjacency Matrix | Adjacency List |
| --------------------- | ---------------- | -------------- |
| **Memory**            | O(V²)            | O(V + E)       |
| **Cek Edge**          | O(1)             | O(V)           |
| **Iterate Neighbors** | O(V)             | O(degree)      |
| **Best For**          | Dense graph      | Sparse graph   |
| **Add Vertex**        | O(V²)            | O(1)           |

---

## 🎯 Latihan Praktikum

### Latihan 1: Stack - Reverse String

```python
def reverse_string(text):
    stack = Stack()
    for char in text:
        stack.push(char)

    result = ""
    while not stack.is_empty():
        result += stack.pop()

    return result

print(reverse_string("HELLO"))  # Output: OLLEH
```

### Latihan 2: Queue - Hot Potato Game

```python
def hot_potato(names, num):
    """Permainan lempar bola - yang ke-num keluar"""
    queue = Queue()
    for name in names:
        queue.enqueue(name)

    while queue.size() > 1:
        for _ in range(num):
            queue.enqueue(queue.dequeue())
        eliminated = queue.dequeue()
        print(f"{eliminated} keluar")

    return queue.dequeue()

winner = hot_potato(["Andi", "Budi", "Citra", "Deni", "Eka"], 3)
print(f"Pemenang: {winner}")
```

### Latihan 3: Graph - Find Path

```python
def find_path_bfs(graph, start, end):
    """Cari jalur dari start ke end"""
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

# Test
g = Graph()
g.add_edge("A", "B")
g.add_edge("A", "C")
g.add_edge("B", "D")
g.add_edge("C", "D")
g.add_edge("D", "E")

path = find_path_bfs(g, "A", "E")
print(f"Jalur dari A ke E: {' -> '.join(path)}")
```

---

## 📝 Rangkuman

### Kapan Menggunakan Apa?

| Struktur Data      | Gunakan Ketika                               |
| ------------------ | -------------------------------------------- |
| **Array**          | Perlu akses cepat dengan index, ukuran tetap |
| **Linked List**    | Sering insert/delete, ukuran dinamis         |
| **Stack**          | LIFO, undo/redo, parsing expression          |
| **Queue**          | FIFO, scheduling, BFS                        |
| **Tree**           | Hierarchical data, searching                 |
| **B-Tree**         | Database index, large datasets               |
| **Graph (Matrix)** | Dense graph, frequent edge checks            |
| **Graph (List)**   | Sparse graph, memory efficient               |

### Kompleksitas Waktu

| Operasi | Array | Linked List | Stack  | Queue  |
| ------- | ----- | ----------- | ------ | ------ |
| Access  | O(1)  | O(n)        | O(1)\* | O(1)\* |
| Insert  | O(n)  | O(1)\*\*    | O(1)   | O(1)   |
| Delete  | O(n)  | O(1)\*\*    | O(1)   | O(1)   |
| Search  | O(n)  | O(n)        | O(n)   | O(n)   |

\*hanya top/front  
\*\*jika tahu posisinya

---

## 🎓 Tips Belajar

1. **Visualisasi** - Gambar struktur data di kertas
2. **Praktek** - Jalankan kode dan modifikasi
3. **Debug** - Gunakan print untuk lihat proses
4. **Pahami konsep** sebelum hafalkan syntax
5. **Buat analogi** sendiri yang mudah diingat

---

## 💡 Pertanyaan Diskusi

1. Kenapa Stack cocok untuk "undo" di text editor?
2. Kapan pakai Array vs Linked List?
3. Bedanya BFS dan DFS dalam mencari jalur?
4. Kenapa B-Tree cocok untuk database?
5. Kapan pakai Matrix vs List untuk Graph?

---

**Selamat Belajar! 🚀**

_"Code is like humor. When you have to explain it, it's bad." – Cory House_
