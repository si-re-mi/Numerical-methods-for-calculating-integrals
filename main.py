import math
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog
import matplotlib.pyplot as plt
import numpy as np

# Імпортуємо наш словник текстів
from lang.lang_ua import TEXTS

# Імпортуємо наші математичні методи з папки methods
from integration_methods.rectangles import rectangle_method
from integration_methods.trapezoid import trapezoid_method
from integration_methods.monte_carlo import monte_carlo_method

# Імпортуємо словник функцій для різних варіантів
from functions import VARIANTS

# Імпортуємо модулі збереження та графіків
from export_utils import save_results_to_file, plot_function_graph

# Створюємо головне вікно програми
root = tk.Tk()

# Задаємо іконку програми
try:
    root.iconbitmap("feather_2.ico")
    """
    Автор Іконки: https://www.flaticon.com/ru/authors/iconixar
    """
except Exception:
    pass  # Якщо файл іконки раптом відсутній, програма не впаде, а піде далі
root.title(TEXTS["window_title"])
root.geometry("800x550")

# --- РЯДОК СТАНУ (Status Bar) ---
status_var = tk.StringVar()
status_var.set(TEXTS["status_ready"])
status_bar = ttk.Label(root, textvariable=status_var, relief=tk.SUNKEN, anchor=tk.W)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# --- ФОРМА ВВЕДЕННЯ ДАНИХ ---
input_frame = ttk.LabelFrame(root, text=TEXTS["input_frame_title"])
input_frame.pack(fill=tk.X, padx=10, pady=10)

# Поле для межі a
label_a = ttk.Label(input_frame, text=TEXTS["label_a"])
label_a.grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
entry_a = ttk.Entry(input_frame, width=10)
entry_a.insert(0, "0.8")
entry_a.grid(row=0, column=1, padx=5, pady=5)

# Поле для межі b
label_b = ttk.Label(input_frame, text=TEXTS["label_b"])
label_b.grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
entry_b = ttk.Entry(input_frame, width=10)
entry_b.insert(0, "1.6")
entry_b.grid(row=0, column=3, padx=5, pady=5)

# --- ВИБІР ВАРІАНТА (ФУНКЦІЇ) ---
label_variant = ttk.Label(input_frame, text=TEXTS["label_variant"])
label_variant.grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)

variant_combobox = ttk.Combobox(input_frame, values=list(VARIANTS.keys()), width=45, state="readonly")
variant_combobox.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)
variant_combobox.current(0)  # Встановлюємо перший варіант за замовчуванням

# Поле для введення власної функції
label_custom = ttk.Label(input_frame, text=TEXTS["label_custom_func"])
label_custom.grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)

entry_custom = ttk.Entry(input_frame, width=45)
entry_custom.insert(0, "1 / np.sqrt(2 * x**2 + 1)")
entry_custom.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

# ФУНКЦІЯ АВТОМАТИЧНОЇ ЗМІНИ МЕЖ ПРИ ВИБОРІ ВАРІАНТА
def on_variant_selected(event):
    selected_variant = variant_combobox.get()
    if selected_variant in VARIANTS:
        variant_data = VARIANTS[selected_variant]
        # Якщо у варіанта задані межі 'a' та 'b', автоматично оновлюємо поля вводу
        if variant_data["a"] is not None and variant_data["b"] is not None:
            entry_a.delete(0, tk.END)
            entry_a.insert(0, str(variant_data["a"]))
            
            entry_b.delete(0, tk.END)
            entry_b.insert(0, str(variant_data["b"]))

# Прив'язуємо подію вибору елемента у випадаючому списку
variant_combobox.bind("<<ComboboxSelected>>", on_variant_selected)

# --- ФУНКЦІЯ РОЗРАХУНКУ ДЛЯ ТАБЛИЦІ N = [10, 20, 50, 100, 1000] ---
def on_calculate_table(clear_table=False):
    # Виконує розрахунок інтеграла для стандартних значень N та заповнює таблицю.
    try:
        status_var.set(TEXTS["status_calculating"])
        
        # Очищуємо таблицю перед новим розрахунком
        for item in tree.get_children():
            tree.delete(item)
        selected_variant = variant_combobox.get()
        
        # Перевіряємо, чи обрано власний варіант
        if selected_variant == TEXTS["custom_variant_name"]:
            custom_str = entry_custom.get()
            try:
                # Створюємо безпечну лямбда-функцію з підтримкою модуля math
                f_custom = lambda x, expr=custom_str: eval(expr, {
                    "__builtins__": {}, 
                    "x": x, 
                    "math": math, 
                    "sin": math.sin, 
                    "cos": math.cos, 
                    "tan": math.tan, 
                    "log": math.log, 
                    "exp": math.exp, 
                    "sqrt": math.sqrt, 
                    "tanh": math.tanh, 
                    "cosh": math.cosh
                })
                analytic_val = "Н/Д"  # Для власних функцій аналітичне значення не задано в словнику
                funcs = {"f": f_custom, "analytic": analytic_val}
            except Exception as e:
                messagebox.showerror(TEXTS["error_expr_title"], f"{TEXTS['error_expr_message']}{str(e)}")
                status_var.set("Помилка у формулі.")
                return
        else:
            funcs = VARIANTS[selected_variant]

        status_var.set(TEXTS["status_calculating"])
        
        # Отримуємо межі інтегрування
        a = float(entry_a.get())
        b = float(entry_b.get())

        # Стандартні значення N згідно з вимогами лабораторної роботи
        n_values = [10, 20, 50, 100, 1000]  #
        analytic_str = str(funcs.get("analytic", "Н/Д"))
        
        for n in n_values:
            # Обчислення трьома методами
            res_rect = rectangle_method(funcs["f"], a, b, n)
            res_trap = trapezoid_method(funcs["f"], a, b, n)
            res_mc = monte_carlo_method(funcs["f"], a, b, n)
        
        # Додаємо рядок у таблицю Treeview
            tree.insert("", tk.END, values=(
                str(n), 
                analytic_str, 
                f"{res_rect:.6f}", 
                f"{res_trap:.6f}", 
                f"{res_mc:.6f}"
            ))
        
        status_var.set(TEXTS["status_done"])
        
    except Exception as e:
        messagebox.showerror(TEXTS["error_title"], f"{TEXTS['error_message']}{str(e)}")
        status_var.set(TEXTS["status_calc_error"])

# --- КНОПКИ ДІЙ ---
# Кнопка запуску розрахунку
btn_calculate = ttk.Button(input_frame, text=TEXTS["btn_calc"], command=on_calculate_table)
btn_calculate.grid(row=3, column=0, columnspan=2, padx=5, pady=10, sticky=tk.EW)

# Кнопка збереження результатів у файл
btn_save = ttk.Button(input_frame, text=TEXTS["save_btn_text"], command=lambda: save_results_to_file(tree))
btn_save.grid(row=3, column=2, padx=5, pady=10, sticky=tk.EW)

# Кнопка побудови графіка
btn_plot = ttk.Button(input_frame, text=TEXTS["plot_btn_text"], command=lambda: plot_function_graph(entry_a, entry_b, variant_combobox, entry_custom))
btn_plot.grid(row=3, column=3, padx=5, pady=10, sticky=tk.EW)

# --- ТАБЛИЦЯ РЕЗУЛЬТАТІВ (Treeview) ---
result_frame = ttk.LabelFrame(root, text=TEXTS["table_frame_title"])
result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

columns = ("n", "analytic", "rectangle", "trapezoid", "monte_carlo")
tree = ttk.Treeview(result_frame, columns=columns, show="headings")

tree.heading("n", text=TEXTS["col_n"])
tree.heading("analytic", text=TEXTS["col_analytic"])
tree.heading("rectangle", text=TEXTS["col_rectangles"])
tree.heading("trapezoid", text=TEXTS["col_trapezoid"])
tree.heading("monte_carlo", text=TEXTS["col_monte_carlo"])

# Налаштування розмірів стовпців
tree.column("n", width=100, anchor=tk.CENTER)
tree.column("analytic", width=140, anchor=tk.CENTER)
tree.column("rectangle", width=160, anchor=tk.CENTER)
tree.column("trapezoid", width=160, anchor=tk.CENTER)
tree.column("monte_carlo", width=160, anchor=tk.CENTER)

tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

root.mainloop()