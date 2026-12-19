import numpy as np
from lang.lang_ua import TEXTS

# Словник варіантів завдань із використанням локалізованих ключів
VARIANTS = {
    # --- Варіант 10 ---
    TEXTS["var_10_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 1), "a": 0.6, "b": 1.5},
    TEXTS["var_10_2"]: {"f": lambda x: np.tan(x**2 + 0.5) / (1 + 2 * x**2), "a": 0.4, "b": 0.8},
    TEXTS["var_10_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 0.3), "a": 0.8, "b": 1.7},

    # --- Власний варіант ---
    TEXTS["custom_variant_name"]: {
        "f": None,
        "analytic": "Н/Д",
        "a": None,
        "b": None
    }
}