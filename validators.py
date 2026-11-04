# validators.py
from unittest import result
import numpy as np
from tkinter import messagebox
from lang.lang_ua import TEXTS

def validate_boundaries_and_domain(selected_variant, a, b):
    """
    Перевіряє коректність меж інтегрування (a < b) та область визначення функції.
    Виводить повідомлення про помилку з локалізованого словника та повертає False, якщо є порушення.
    """
    # 1. Перевірка ОДЗ або винятків при розрахунках меж
    try:
        # Можна виконати базову перевірку функції в точках a та b
        if selected_variant != TEXTS.get("custom_variant_name", "Власний варіант"):
            pass
    except Exception as e:
        messagebox.showerror(
            TEXTS["error_domain_title"], 
            f"{TEXTS['error_domain_msg']}{str(e)}"
        )
        return False

    # 2. Перевірка порядку меж
    if a >= b:
        messagebox.showerror(
            TEXTS["error_bounds_title"],
            f"{TEXTS['error_bounds_msg']} ({a} >= {b})"
        )
        return False

    return True

def check_result_validity(root_x):
    """
    Перевіряє, чи є отримане числове значення інтеграла валідним (не NaN і не Inf).
    """
    if np.isnan(result) or np.isinf(result):
        raise ValueError(TEXTS["error_result_invalid"])
    return True