import numpy as np
from lang.lang_ua import TEXTS

# Словник варіантів завдань із використанням локалізованих ключів
VARIANTS = {
    # --- Варіант 1 ---
    TEXTS["var_1_1"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1), "a": 0.8, "b": 1.6},
    TEXTS["var_1_2"]: {"f": lambda x: np.log10(x + 2) / x, "a": 1.2, "b": 2.0},
    TEXTS["var_1_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2.3), "a": 0.32, "b": 0.66},

    # --- Варіант 2 ---
    TEXTS["var_2_1"]: {"f": lambda x: 1 / np.sqrt(x**2 + 3.2), "a": 1.2, "b": 2.7},
    TEXTS["var_2_2"]: {"f": lambda x: (x + 1) * np.sin(x), "a": 1.6, "b": 2.4},
    TEXTS["var_2_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 4), "a": 0.5, "b": 2.3},

    # --- Варіант 3 ---
    TEXTS["var_3_1"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.3), "a": 1.0, "b": 2.0},
    TEXTS["var_3_2"]: {"f": lambda x: np.tan(x**2) / (x**2 + 1), "a": 0.2, "b": 1.0},
    TEXTS["var_3_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.6), "a": 0.15, "b": 0.5},

    # --- Варіант 4 ---
    TEXTS["var_4_1"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1), "a": 0.2, "b": 1.2},
    TEXTS["var_4_2"]: {"f": lambda x: np.cos(x) / (x + 1), "a": 0.6, "b": 1.4},
    TEXTS["var_4_3"]: {"f": lambda x: 1 / np.sqrt(1.5 * x**2 + 0.7), "a": 1.4, "b": 2.6},

    # --- Варіант 5 ---
    TEXTS["var_5_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 3), "a": 0.8, "b": 1.4},
    TEXTS["var_5_2"]: {"f": lambda x: np.sqrt(x) * np.cos(x**2), "a": 0.4, "b": 1.2},
    TEXTS["var_5_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 - 0.4), "a": 1.3, "b": 2.1},

    # --- Варіант 6 ---
    TEXTS["var_6_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 2), "a": 0.4, "b": 1.2},
    TEXTS["var_6_2"]: {"f": lambda x: np.sin(2 * x) / x**2, "a": 0.8, "b": 1.2},
    TEXTS["var_6_3"]: {"f": lambda x: 1 / np.sqrt(12 * x**2 + 0.5), "a": 0.6, "b": 1.4},

    # --- Варіант 7 ---
    TEXTS["var_7_1"]: {"f": lambda x: 1 / np.sqrt(3 * x - 1), "a": 1.4, "b": 2.1},
    TEXTS["var_7_2"]: {"f": lambda x: np.log10(x**2 + 1) / x, "a": 0.8, "b": 1.6},
    TEXTS["var_7_3"]: {"f": lambda x: 1 / np.sqrt(0.2 * x**2 + 1), "a": 1.3, "b": 2.5},

    # --- Варіант 8 ---
    TEXTS["var_8_1"]: {"f": lambda x: 1 / np.sqrt(x + 0.5), "a": 0.4, "b": 1.2},
    TEXTS["var_8_2"]: {"f": lambda x: np.cos(x) / (x + 2), "a": 0.4, "b": 1.2},
    TEXTS["var_8_3"]: {"f": lambda x: 1 / np.sqrt(x**2 - 3), "a": 2.1, "b": 3.6},

    # --- Варіант 9 ---
    TEXTS["var_9_1"]: {"f": lambda x: 1 / np.sqrt(x + 3), "a": 0.4, "b": 1.2},
    TEXTS["var_9_2"]: {"f": lambda x: (2 * x + 0.5) * np.sin(x), "a": 0.4, "b": 1.2},
    TEXTS["var_9_3"]: {"f": lambda x: 1 / np.sqrt(0.5 * x**2 + 1.5), "a": 1.2, "b": 2.0},

    # --- Варіант 10 ---
    TEXTS["var_10_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 1), "a": 0.6, "b": 1.5},
    TEXTS["var_10_2"]: {"f": lambda x: np.tan(x**2 + 0.5) / (1 + 2 * x**2), "a": 0.4, "b": 0.8},
    TEXTS["var_10_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 0.3), "a": 0.8, "b": 1.7},

    # --- Варіант 11 ---
    TEXTS["var_11_1"]: {"f": lambda x: 1 / np.sqrt(x - 1), "a": 2.0, "b": 3.5},
    TEXTS["var_11_2"]: {"f": lambda x: np.sin(x) / (x + 1), "a": 0.18, "b": 0.98},
    TEXTS["var_11_3"]: {"f": lambda x: 1 / np.sqrt(0.5 * x**2 + 1), "a": 3.2, "b": 4.0},

    # --- Варіант 12 ---
    TEXTS["var_12_1"]: {"f": lambda x: 1 / np.sqrt(x + 2), "a": 0.5, "b": 1.3},
    TEXTS["var_12_2"]: {"f": lambda x: np.sqrt(x + 1) * np.cos(x**2), "a": 0.2, "b": 1.8},
    TEXTS["var_12_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 0.7), "a": 1.4, "b": 2.0},

    # --- Варіант 13 ---
    TEXTS["var_13_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 2), "a": 0.4, "b": 1.2},
    TEXTS["var_13_2"]: {"f": lambda x: x**2 * np.log10(x), "a": 1.4, "b": 3.0},
    TEXTS["var_13_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1.2), "a": 1.2, "b": 2.0},

    # --- Варіант 14 ---
    TEXTS["var_14_1"]: {"f": lambda x: 1 / np.sqrt(3 * x + 1), "a": 1.4, "b": 2.2},
    TEXTS["var_14_2"]: {"f": lambda x: np.log10(x**2 + 2) / (x + 1), "a": 1.4, "b": 2.2},
    TEXTS["var_14_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 0.8), "a": 0.6, "b": 1.6},

    # --- Варіант 15 ---
    TEXTS["var_15_1"]: {"f": lambda x: 1 / np.sqrt(x + 4), "a": 0.8, "b": 1.8},
    TEXTS["var_15_2"]: {"f": lambda x: np.cos(x**2) / (x + 1), "a": 0.4, "b": 1.2},
    TEXTS["var_15_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2.5), "a": 1.6, "b": 2.2},

    # --- Варіант 16 ---
    TEXTS["var_16_1"]: {"f": lambda x: 1 / np.sqrt(x + 2.5), "a": 1.6, "b": 2.2},
    TEXTS["var_16_2"]: {"f": lambda x: (x**2 + 1) * np.sin(x - 0.5), "a": 1.3, "b": 2.1},
    TEXTS["var_16_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 4), "a": 0.8, "b": 1.8},

    # --- Варіант 17 ---
    TEXTS["var_17_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 1), "a": 3.2, "b": 4.0},
    TEXTS["var_17_2"]: {"f": lambda x: x**2 * np.cos(x), "a": 0.6, "b": 1.4},
    TEXTS["var_17_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 + 1), "a": 1.4, "b": 2.2},

    # --- Варіант 18 ---
    TEXTS["var_18_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 1.5), "a": 1.2, "b": 2.0},
    TEXTS["var_18_2"]: {"f": lambda x: np.log10(x**2 + 3) / (2 * x), "a": 1.2, "b": 2.0},
    TEXTS["var_18_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 0.6), "a": 1.2, "b": 2.6},

    # --- Варіант 19 ---
    TEXTS["var_19_1"]: {"f": lambda x: 1 / np.sqrt(0.2 * x + 1), "a": 1.3, "b": 2.5},
    TEXTS["var_19_2"]: {"f": lambda x: np.log10(x**2 + 0.8) / (x - 1), "a": 2.5, "b": 3.3},
    TEXTS["var_19_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2), "a": 0.5, "b": 1.3},

    # --- Варіант 20 ---
    TEXTS["var_20_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 1.6), "a": 0.15, "b": 0.5},
    TEXTS["var_20_2"]: {"f": lambda x: np.tan(x**2) / (x + 1), "a": 0.5, "b": 1.2},
    TEXTS["var_20_3"]: {"f": lambda x: 1 / np.sqrt(x**2 - 1), "a": 2.0, "b": 3.5},

    # --- Варіант 21 ---
    TEXTS["var_21_1"]: {"f": lambda x: 1 / np.sqrt(12 * x + 0.5), "a": 0.6, "b": 1.4},
    TEXTS["var_21_2"]: {"f": lambda x: np.sin(x**2 - 1) / (2 * np.sqrt(x)), "a": 1.3, "b": 2.1},
    TEXTS["var_21_3"]: {"f": lambda x: 1 / np.sqrt(1 + 2 * x**2), "a": 0.6, "b": 1.5},

    # --- Варіант 22 ---
    TEXTS["var_22_1"]: {"f": lambda x: 1 / np.sqrt(3 * x - 0.4), "a": 1.3, "b": 2.1},
    TEXTS["var_22_2"]: {"f": lambda x: (x + 1) * np.cos(x**2), "a": 0.2, "b": 1.0},
    TEXTS["var_22_3"]: {"f": lambda x: 1 / np.sqrt(3 + x**2), "a": 0.4, "b": 1.2},

    # --- Варіант 23 ---
    TEXTS["var_23_1"]: {"f": lambda x: 1 / np.sqrt(1.5 * x + 0.2), "a": 1.4, "b": 2.6},
    TEXTS["var_23_2"]: {"f": lambda x: np.sin(x**2 - 0.4) / (x + 2), "a": 0.8, "b": 1.2},
    TEXTS["var_23_3"]: {"f": lambda x: 1 / np.sqrt(0.5 + x**2), "a": 1.2, "b": 2.4},

    # --- Варіант 24 ---
    TEXTS["var_24_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 4), "a": 0.5, "b": 2.3},
    TEXTS["var_24_2"]: {"f": lambda x: (np.sqrt(x) + 1) * np.log10(x + 3), "a": 0.15, "b": 0.63},
    TEXTS["var_24_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 - 1), "a": 1.4, "b": 2.1},

    # --- Варіант 25 ---
    TEXTS["var_25_1"]: {"f": lambda x: 1 / np.sqrt(x + 0.8), "a": 0.6, "b": 1.6},
    TEXTS["var_25_2"]: {"f": lambda x: np.log10(x**2 + 1) / (2 * x - 1), "a": 1.2, "b": 2.8},
    TEXTS["var_25_3"]: {"f": lambda x: 1 / np.sqrt(2 + 0.5 * x**2), "a": 0.4, "b": 1.2},

    # --- Варіант 26 ---
    TEXTS["var_26_1"]: {"f": lambda x: 1 / np.sqrt(x + 1.2), "a": 1.2, "b": 2.0},
    TEXTS["var_26_2"]: {"f": lambda x: (np.sqrt(x) + 1) * np.tan(2 * x), "a": 0.6, "b": 0.72},
    TEXTS["var_26_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 3), "a": 0.8, "b": 1.4},

    # --- Варіант 27 ---
    TEXTS["var_27_1"]: {"f": lambda x: 1 / np.sqrt(x + 3), "a": 2.1, "b": 3.6},
    TEXTS["var_27_2"]: {"f": lambda x: np.cos(x) / (x**2 + 1), "a": 0.8, "b": 1.2},
    TEXTS["var_27_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1), "a": 0.2, "b": 1.2},

    # --- Варіант 28 ---
    TEXTS["var_28_1"]: {"f": lambda x: 1 / np.sqrt(x + 4), "a": 0.5, "b": 2.3},
    TEXTS["var_28_2"]: {"f": lambda x: (x / 2 + 1) * np.sin(x / 2), "a": 1.2, "b": 2.8},
    TEXTS["var_28_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.3), "a": 1.0, "b": 2.0},

    # --- Варіант 29 ---
    TEXTS["var_29_1"]: {"f": lambda x: 1 / np.sqrt(x + 2.5), "a": 0.32, "b": 0.66},
    TEXTS["var_29_2"]: {"f": lambda x: np.log10(x**2 + 1) / (x + 1), "a": 0.8, "b": 1.6},
    TEXTS["var_29_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 3.2), "a": 1.2, "b": 2.7},

    # --- Власний варіант ---
    TEXTS["custom_variant_name"]: {
        "f": None,
        "analytic": "Н/Д",
        "a": None,
        "b": None
    }
}