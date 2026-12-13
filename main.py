import math
import numpy as np
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Імпортуємо наш словник текстів
from lang.lang_ua import TEXTS

# Імпортуємо наші математичні методи
from integration_methods.rectangles import rectangle_method
from integration_methods.trapezoid import trapezoid_method
from integration_methods.monte_carlo import monte_carlo_method

# Імпортуємо словник функцій для різних варіантів
from functions import VARIANTS

# Імпортуємо модулі збереження та вбудованих графіків
from export_utils import save_results_to_file, plot_function_graph, EmbeddedGraphPanel

# Імпортуємо модуль для форматування аналітичного значення
from analytic_utils import format_analytic_value
from validators import validate_boundaries_and_domain

# Створюємо головне вікно програми
root = tk.Tk()

# Задаємо іконку програми
try:
    root.iconbitmap("feather_2.ico")
    """
    Автор Іконки: https://www.flaticon.com/ru/authors/iconixar
    """
except Exception:
    pass
root.title(TEXTS["window_title"])
root.geometry("850x650")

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
entry_a.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)

# Поле для межі b
label_b = ttk.Label(input_frame, text=TEXTS["label_b"])
label_b.grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
entry_b = ttk.Entry(input_frame, width=10)
entry_b.insert(0, "1.6")
entry_b.grid(row=0, column=3, padx=5, pady=5, sticky=tk.W)

# --- ВИБІР ВАРІАНТА (ФУНКЦІЇ) ---
label_variant = ttk.Label(input_frame, text=TEXTS["label_variant"])
label_variant.grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)

variant_combobox = ttk.Combobox(input_frame, values=list(VARIANTS.keys()), width=48, state="readonly")
variant_combobox.grid(row=1, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)
variant_combobox.current(0)

# Поле для введення власної функції
label_custom = ttk.Label(input_frame, text=TEXTS["label_custom_func"])
label_custom.grid(row=2, column=0, padx=5, pady=5, sticky=tk.W)

entry_custom = ttk.Entry(input_frame, width=48)
entry_custom.insert(0, "1 / np.sqrt(2 * x**2 + 1)")
entry_custom.grid(row=2, column=1, columnspan=3, padx=5, pady=5, sticky=tk.W)

# --- ПАРАМЕТРИ ВІЗУАЛІЗАЦІЇ МЕТОДУ ---
label_plot_method = ttk.Label(input_frame, text=TEXTS.get("label_plot_method", "Метод графіка:"))
label_plot_method.grid(row=3, column=0, padx=5, pady=5, sticky=tk.W)

method_combobox = ttk.Combobox(
    input_frame,
    values=[
        TEXTS["method_rectangles"],
        TEXTS["method_trapezoid"],
        TEXTS["method_monte_carlo"],
    ],
    width=22,
    state="readonly",
)
method_combobox.grid(row=3, column=1, padx=5, pady=5, sticky=tk.W)
method_combobox.current(0)

label_plot_n = ttk.Label(input_frame, text=TEXTS.get("label_plot_n", "N для графіка:"))
label_plot_n.grid(row=3, column=2, padx=5, pady=5, sticky=tk.W)

n_spinbox = ttk.Spinbox(input_frame, from_=2, to=200, width=8)
n_spinbox.set("10")
n_spinbox.grid(row=3, column=3, padx=5, pady=5, sticky=tk.W)


# ФУНКЦІЯ АВТОМАТИЧНОЇ ЗМІНИ МЕЖ ПРИ ВИБОРІ ВАРІАНТА
def on_variant_selected(event):
    selected_variant = variant_combobox.get()
    if selected_variant in VARIANTS:
        variant_data = VARIANTS[selected_variant]
        if variant_data.get("a") is not None and variant_data.get("b") is not None:
            entry_a.delete(0, tk.END)
            entry_a.insert(0, str(variant_data["a"]))

            entry_b.delete(0, tk.END)
            entry_b.insert(0, str(variant_data["b"]))


variant_combobox.bind("<<ComboboxSelected>>", on_variant_selected)


# --- ФУНКЦІЯ РОЗРАХУНКУ ДЛЯ ТАБЛИЦІ N = [10, 20, 50, 100, 1000] ---
def on_calculate_table(clear_table=False):
    """Виконує розрахунок інтеграла для стандартних значень N та заповнює таблицю."""
    try:
        status_var.set(TEXTS["status_calculating"])

        for item in tree.get_children():
            tree.delete(item)

        selected_variant = variant_combobox.get()

        if selected_variant == TEXTS["custom_variant_name"]:
            custom_str = entry_custom.get()
            try:
                f_custom = lambda x, expr=custom_str: eval(
                    expr,
                    {
                        "__builtins__": {},
                        "x": x,
                        "np": np,
                        "numpy": np,
                        "math": math,
                        "sin": np.sin,
                        "cos": np.cos,
                        "tan": np.tan,
                        "log": np.log,
                        "log10": np.log10,
                        "exp": np.exp,
                        "sqrt": np.sqrt,
                        "tanh": np.tanh,
                        "cosh": np.cosh,
                        "sinh": np.sinh,
                        "abs": np.abs,
                        "pi": np.pi,
                        "e": np.e,
                    },
                )
                funcs = {"f": f_custom, "analytic": "Н/Д"}
            except Exception as e:
                messagebox.showerror(TEXTS["error_expr_title"], f"{TEXTS['error_expr_message']}{str(e)}")
                status_var.set(TEXTS["status_calc_error"])
                return
        else:
            funcs = VARIANTS[selected_variant]

        a = float(entry_a.get())
        b = float(entry_b.get())

        if not validate_boundaries_and_domain(a, b, funcs["f"]):
            status_var.set(TEXTS["status_calc_error"])
            return

        n_values = [10, 20, 50, 100, 1000]
        analytic_str = format_analytic_value(
            funcs["f"],
            a,
            b,
            cache_key=selected_variant if selected_variant != TEXTS["custom_variant_name"] else None,
            fallback="Н/Д",
            decimals=6,
        )

        for n in n_values:
            res_rect = rectangle_method(funcs["f"], a, b, n)
            res_trap = trapezoid_method(funcs["f"], a, b, n)
            res_mc = monte_carlo_method(funcs["f"], a, b, n)

            tree.insert(
                "",
                tk.END,
                values=(
                    str(n),
                    analytic_str,
                    f"{res_rect:.6f}",
                    f"{res_trap:.6f}",
                    f"{res_mc:.6f}",
                ),
            )

        notebook.select(table_tab)
        status_var.set(TEXTS["status_done"])

    except Exception as e:
        messagebox.showerror(TEXTS["error_title"], f"{TEXTS['error_message']}{str(e)}")
        status_var.set(TEXTS["status_calc_error"])


# --- ВКЛАДКИ ТАБЛИЦІ ТА ГРАФІКА ---
notebook = ttk.Notebook(root)
notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

table_tab = ttk.Frame(notebook)
graph_tab = ttk.Frame(notebook)

notebook.add(table_tab, text=TEXTS.get("tab_table", "Таблиця"))
notebook.add(graph_tab, text=TEXTS.get("tab_graph", "Графік"))

# --- КНОПКИ ДІЙ ---
btn_calculate = ttk.Button(input_frame, text=TEXTS["btn_calc"], command=on_calculate_table)
btn_calculate.grid(row=4, column=0, columnspan=2, padx=5, pady=10, sticky=tk.EW)

btn_save = ttk.Button(input_frame, text=TEXTS["save_btn_text"], command=lambda: save_results_to_file(tree))
btn_save.grid(row=4, column=2, padx=5, pady=10, sticky=tk.EW)

btn_plot = ttk.Button(
    input_frame,
    text=TEXTS["plot_btn_text"],
    command=lambda: plot_function_graph(
        entry_a,
        entry_b,
        variant_combobox,
        entry_custom,
        graph_panel=graph_panel,    
        notebook=notebook,
        graph_tab=graph_tab,
        method_combobox=method_combobox,
        n_spinbox=n_spinbox,
    ),
)
btn_plot.grid(row=4, column=3, padx=5, pady=10, sticky=tk.EW)

# --- ТАБЛИЦЯ РЕЗУЛЬТАТІВ (Treeview) ---
result_frame = ttk.LabelFrame(table_tab, text=TEXTS["table_frame_title"])
result_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

columns = ("n", "analytic", "rectangle", "trapezoid", "monte_carlo")
tree = ttk.Treeview(result_frame, columns=columns, show="headings")

tree.heading("n", text=TEXTS["col_n"])
tree.heading("analytic", text=TEXTS["col_analytic"])
tree.heading("rectangle", text=TEXTS["col_rectangles"])
tree.heading("trapezoid", text=TEXTS["col_trapezoid"])
tree.heading("monte_carlo", text=TEXTS["col_monte_carlo"])

tree.column("n", width=100, anchor=tk.CENTER)
tree.column("analytic", width=140, anchor=tk.CENTER)
tree.column("rectangle", width=160, anchor=tk.CENTER)
tree.column("trapezoid", width=160, anchor=tk.CENTER)
tree.column("monte_carlo", width=160, anchor=tk.CENTER)

tree.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

# --- ВБУДОВАНА ПАНЕЛЬ ГРАФІКА ---
graph_panel = EmbeddedGraphPanel(graph_tab)

root.mainloop()