# export_utils.py
import math
from tkinter import filedialog, messagebox
import matplotlib.pyplot as plt
import numpy as np
from lang.lang_ua import TEXTS
from functions import VARIANTS

def save_results_to_file(tree):
    """Зберігає поточні дані з таблиці Treeview у текстовий файл з урахуванням локалізації."""
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("CSV Files", "*.csv"), ("All Files", "*.*")],
        title=TEXTS["save_file_title"]
    )
    if not file_path:
        return
    
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            # Отримуємо заголовки стовпців
            columns = tree["columns"]
            headers = [tree.heading(col, "text") for col in columns]
            f.write("\t".join(headers) + "\n")
            f.write("-" * 60 + "\n")
            
            # Отримуємо всі рядки з таблиці
            for row_id in tree.get_children():
                row_values = tree.item(row_id, "values")
                f.write("\t".join(map(str, row_values)) + "\n")

        messagebox.showinfo(TEXTS["save_success_title"], TEXTS["save_success_msg"])
    except Exception as e:
        messagebox.showerror(TEXTS["save_error_title"], f"{str(e)}")

def plot_function_graph(entry_a, entry_b, variant_combobox, entry_custom):
    # Будує графік функції на заданому інтервалі [a, b] за допомогою matplotlib.
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())

        if a >= b:
            messagebox.showerror(TEXTS["error_bounds_title"], TEXTS["error_bounds_msg"])
            return

        selected_variant = variant_combobox.get()
        
        # Визначаємо функцію для побудови графіка
        if selected_variant == TEXTS["custom_variant_name"]:
            custom_str = entry_custom.get()
            f = lambda x: eval(custom_str, {"__builtins__": {}, "x": x, "np": np, "math": __import__("math"), "sqrt": np.sqrt, "sin": np.sin, "cos": np.cos, "tan": np.tan, "log": np.log10, "exp": np.exp})
            title_text = f"Власна функція: {custom_str}"
        else:
            # Імпортуємо VARIANTS тут, щоб уникнути циклового імпорту
            from functions import VARIANTS
            if selected_variant in VARIANTS:
                f = VARIANTS[selected_variant]["f"]
                title_text = selected_variant
            else:
                return

        # Створюємо масив точок для плавної лінії графіка (з невеликим запасом ліворуч і праворуч)
        padding = (b - a) * 0.2 if b != a else 1.0
        x_vals = np.linspace(a - padding, b + padding, 400)
        
        # Обчислюємо значення функції (захист від вильотів у領域 ОДЗ)
        with np.errstate(divide='ignore', invalid='ignore'):
            y_vals = f(x_vals)

        plt.figure(figsize=(8, 5))
        plt.plot(x_vals, y_vals, label="f(x)", color="blue", linewidth=2)
        
        # Зафарбовуємо площу під кривою на відрізку [a, b] для наочності інтеграла
        x_fill = np.linspace(a, b, 200)
        y_fill = f(x_fill)
        plt.fill_between(x_fill, y_fill, color="skyblue", alpha=0.4, label=f"Інтеграл на [{a}, {b}]")

        plt.axhline(0, color="black", linewidth=1, linestyle="--")
        plt.axvline(0, color="black", linewidth=1, linestyle="--")
        plt.title(title_text)
        plt.xlabel("x")
        plt.ylabel("f(x)")
        plt.grid(True, linestyle=":", alpha=0.6)
        plt.legend()
        plt.show()

    except Exception as e:
        messagebox.showerror("Помилка побудови графіка", f"Не вдалося побудувати графік: {str(e)}")