# main.py
import tkinter as tk
from Stacks import Stack
from Queues import Queue
from setsadt import SetADT
from polinomial import Polynomial

# Crear ventana
root = tk.Tk()
root.title("ADT Lineales - Pila y Cola")

# ------------------ PILA ------------------
stack = Stack()

frame_stack = tk.LabelFrame(root, text="Pila", padx=10, pady=10)
frame_stack.pack(padx=10, pady=10, fill="x")

label_stack = tk.Label(frame_stack, text="Pila: []", font=("Arial", 12))
label_stack.pack(pady=5)

entry_stack = tk.Entry(frame_stack)
entry_stack.pack(pady=5)

def push_item():
    value = entry_stack.get()
    if value:
        stack.push(value)
        entry_stack.delete(0, tk.END)
        update_stack_label()

def pop_item():
    stack.pop()
    update_stack_label()

def update_stack_label():
    label_stack.config(text=f"Pila: {stack.get_items()}")

btn_push = tk.Button(frame_stack, text="Apilar (Push)", command=push_item)
btn_push.pack(pady=2)

btn_pop = tk.Button(frame_stack, text="Desapilar (Pop)", command=pop_item)
btn_pop.pack(pady=2)

# ------------------ COLA ------------------
queue = Queue()

frame_queue = tk.LabelFrame(root, text="Cola", padx=10, pady=10)
frame_queue.pack(padx=10, pady=10, fill="x")

label_queue = tk.Label(frame_queue, text="Cola: []", font=("Arial", 12))
label_queue.pack(pady=5)

entry_queue = tk.Entry(frame_queue)
entry_queue.pack(pady=5)

def enqueue_item():
    value = entry_queue.get()
    if value:
        queue.enqueue(value)
        entry_queue.delete(0, tk.END)
        update_queue_label()

def dequeue_item():
    queue.dequeue()
    update_queue_label()

def update_queue_label():
    label_queue.config(text=f"Cola: {queue.get_items()}")

btn_enqueue = tk.Button(frame_queue, text="Encolar (Enqueue)", command=enqueue_item)
btn_enqueue.pack(pady=2)

btn_dequeue = tk.Button(frame_queue, text="Desencolar (Dequeue)", command=dequeue_item)
btn_dequeue.pack(pady=2)

# ------------------ CONJUNTOS ------------------
setA = SetADT()
setB = SetADT()

frame_sets = tk.LabelFrame(root, text="Conjuntos", padx=10, pady=10)
frame_sets.pack(padx=10, pady=10, fill="x")

label_A = tk.Label(frame_sets, text="Conjunto A: []", font=("Arial", 12))
label_A.pack(pady=2)

label_B = tk.Label(frame_sets, text="Conjunto B: []", font=("Arial", 12))
label_B.pack(pady=2)

# Entradas para A y B
entry_A = tk.Entry(frame_sets)
entry_A.pack(pady=2)
entry_B = tk.Entry(frame_sets)
entry_B.pack(pady=2)

def add_to_A():
    value = entry_A.get()
    if value:
        setA.add(value)
        entry_A.delete(0, tk.END)
        update_sets()

def add_to_B():
    value = entry_B.get()
    if value:
        setB.add(value)
        entry_B.delete(0, tk.END)
        update_sets()

def update_sets():
    label_A.config(text=f"Conjunto A: {setA.get_items()}")
    label_B.config(text=f"Conjunto B: {setB.get_items()}")

# Botones para agregar elementos
btn_add_A = tk.Button(frame_sets, text="Agregar a A", command=add_to_A)
btn_add_A.pack(pady=2)

btn_add_B = tk.Button(frame_sets, text="Agregar a B", command=add_to_B)
btn_add_B.pack(pady=2)

# Resultado de operaciones
label_result = tk.Label(frame_sets, text="Resultado: []", font=("Arial", 12))
label_result.pack(pady=5)

def show_union():
    result = setA.union(setB)
    label_result.config(text=f"Unión: {result}")

def show_intersection():
    result = setA.intersection(setB)
    label_result.config(text=f"Intersección: {result}")

def show_difference():
    result = setA.difference(setB)
    label_result.config(text=f"Diferencia A-B: {result}")

# Botones para operaciones
btn_union = tk.Button(frame_sets, text="Unión", command=show_union)
btn_union.pack(pady=2)

btn_intersection = tk.Button(frame_sets, text="Intersección", command=show_intersection)
btn_intersection.pack(pady=2)

btn_difference = tk.Button(frame_sets, text="Diferencia A-B", command=show_difference)
btn_difference.pack(pady=2)


# ------------------ Polinomios ---------------------------
poly1 = Polynomial()
poly2 = Polynomial()

frame_poly = tk.LabelFrame(root, text="Polinomios", padx=10, pady=10)
frame_poly.pack(padx=10, pady=10, fill="x")

label_poly1 = tk.Label(frame_poly, text="Polinomio 1: 0", font=("Arial", 12))
label_poly1.pack(pady=2)
label_poly2 = tk.Label(frame_poly, text="Polinomio 2: 0", font=("Arial", 12))
label_poly2.pack(pady=2)
label_poly_result = tk.Label(frame_poly, text="Resultado: 0", font=("Arial", 12))
label_poly_result.pack(pady=5)

# Entradas para coeficientes
entry_poly1 = tk.Entry(frame_poly)
entry_poly1.pack(pady=2)
entry_poly2 = tk.Entry(frame_poly)
entry_poly2.pack(pady=2)

def add_term_poly1():
    try:
        coef = int(entry_poly1.get())
        poly1.coefficients.append(coef)
        entry_poly1.delete(0, tk.END)
        label_poly1.config(text=f"Polinomio 1: {poly1}")
    except ValueError:
        pass

def add_term_poly2():
    try:
        coef = int(entry_poly2.get())
        poly2.coefficients.append(coef)
        entry_poly2.delete(0, tk.END)
        label_poly2.config(text=f"Polinomio 2: {poly2}")
    except ValueError:
        pass

def sum_polynomials():
    result = poly1.add(poly2)
    label_poly_result.config(text=f"Resultado: {result}")

def subtract_polynomials():
    result = poly1.subtract(poly2)
    label_poly_result.config(text=f"Resultado: {result}")

# Botones
btn_add_poly1 = tk.Button(frame_poly, text="Agregar término a P1", command=add_term_poly1)
btn_add_poly1.pack(pady=2)
btn_add_poly2 = tk.Button(frame_poly, text="Agregar término a P2", command=add_term_poly2)
btn_add_poly2.pack(pady=2)
btn_sum_poly = tk.Button(frame_poly, text="Sumar P1 + P2", command=sum_polynomials)
btn_sum_poly.pack(pady=2)
btn_sub_poly = tk.Button(frame_poly, text="Restar P1 - P2", command=subtract_polynomials)
btn_sub_poly.pack(pady=2)

# ------------------ LOOP ------------------
root.mainloop()