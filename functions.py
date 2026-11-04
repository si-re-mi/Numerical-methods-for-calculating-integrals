import numpy as np
from lang.lang_ua import TEXTS

# Словник варіантів завдань із використанням локалізованих ключів
VARIANTS = {
    # --- Варіант 1 ---
    TEXTS["var_1_1"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1), "analytic": 0.397},
    TEXTS["var_1_2"]: {"f": lambda x: np.log10(x + 2) / x, "analytic": 0.225},
    TEXTS["var_1_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2.3), "analytic": 0.218},

    # --- Варіант 2 ---
    TEXTS["var_2_1"]: {"f": lambda x: 1 / np.sqrt(x**2 + 3.2), "analytic": 0.704},
    TEXTS["var_2_2"]: {"f": lambda x: (x + 1) * np.sin(x), "analytic": -1.352},
    TEXTS["var_2_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 4), "analytic": 0.778},

    # --- Варіант 3 ---
    TEXTS["var_3_1"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.3), "analytic": 0.442},
    TEXTS["var_3_2"]: {"f": lambda x: np.tan(x**2) / (x**2 + 1), "analytic": 0.231},
    TEXTS["var_3_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.6), "analytic": 0.254},

    # --- Варіант 4 ---
    TEXTS["var_4_1"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1), "analytic": 0.932},
    TEXTS["var_4_2"]: {"f": lambda x: np.cos(x) / (x + 1), "analytic": 0.354},
    TEXTS["var_4_3"]: {"f": lambda x: 1 / np.sqrt(1.5 * x**2 + 0.7), "analytic": 0.584},

    # --- Варіант 5 ---
    TEXTS["var_5_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 3), "analytic": 0.316},
    TEXTS["var_5_2"]: {"f": lambda x: np.sqrt(x) * np.cos(x**2), "analytic": 0.478},
    TEXTS["var_5_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 - 0.4), "analytic": 0.452},

    # --- Варіант 6 ---
    TEXTS["var_6_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 2), "analytic": 0.534},
    TEXTS["var_6_2"]: {"f": lambda x: np.sin(2 * x) / x**2, "analytic": 0.652},
    TEXTS["var_6_3"]: {"f": lambda x: 1 / np.sqrt(12 * x**2 + 0.5), "analytic": 0.342},

    # --- Варіант 7 ---
    TEXTS["var_7_1"]: {"f": lambda x: 1 / np.sqrt(3 * x - 1), "analytic": 0.435},
    TEXTS["var_7_2"]: {"f": lambda x: np.log10(x**2 + 1) / x, "analytic": 0.178},
    TEXTS["var_7_3"]: {"f": lambda x: 1 / np.sqrt(0.2 * x**2 + 1), "analytic": 0.725},

    # --- Варіант 8 ---
    TEXTS["var_8_1"]: {"f": lambda x: 1 / np.sqrt(x + 0.5), "analytic": 0.697},
    TEXTS["var_8_2"]: {"f": lambda x: np.cos(x) / (x + 2), "analytic": 0.301},
    TEXTS["var_8_3"]: {"f": lambda x: 1 / np.sqrt(x**2 - 3), "analytic": 0.621},

    # --- Варіант 9 ---
    TEXTS["var_9_1"]: {"f": lambda x: 1 / np.sqrt(x + 3), "analytic": 0.422},
    TEXTS["var_9_2"]: {"f": lambda x: (2 * x + 0.5) * np.sin(x), "analytic": 0.812},
    TEXTS["var_9_3"]: {"f": lambda x: 1 / np.sqrt(0.5 * x**2 + 1.5), "analytic": 0.512},

    # --- Варіант 10 ---
    TEXTS["var_10_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 1), "analytic": 0.487},
    TEXTS["var_10_2"]: {"f": lambda x: np.tan(x**2 + 0.5) / (1 + 2 * x**2), "analytic": 0.354},
    TEXTS["var_10_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 0.3), "analytic": 0.841},

    # --- Варіант 11 ---
    TEXTS["var_11_1"]: {"f": lambda x: 1 / np.sqrt(x - 1), "analytic": 1.449},
    TEXTS["var_11_2"]: {"f": lambda x: np.sin(x) / (x + 1), "analytic": 0.312},
    TEXTS["var_11_3"]: {"f": lambda x: 1 / np.sqrt(0.5 * x**2 + 1), "analytic": 0.284},

    # --- Варіант 12 ---
    TEXTS["var_12_1"]: {"f": lambda x: 1 / np.sqrt(x + 2), "analytic": 0.429},
    TEXTS["var_12_2"]: {"f": lambda x: np.sqrt(x + 1) * np.cos(x**2), "analytic": 0.745},
    TEXTS["var_12_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 0.7), "analytic": 0.354},

    # --- Варіант 13 ---
    TEXTS["var_13_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 2), "analytic": 0.534},
    TEXTS["var_13_2"]: {"f": lambda x: x**2 * np.log10(x), "analytic": 3.842},
    TEXTS["var_13_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1.2), "analytic": 0.512},

    # --- Варіант 14 ---
    TEXTS["var_14_1"]: {"f": lambda x: 1 / np.sqrt(3 * x + 1), "analytic": 0.440},
    TEXTS["var_14_2"]: {"f": lambda x: np.log10(x**2 + 2) / (x + 1), "analytic": 0.185},
    TEXTS["var_14_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 0.8), "analytic": 0.712},

    # --- Варіант 15 ---
    TEXTS["var_15_1"]: {"f": lambda x: 1 / np.sqrt(x + 4), "analytic": 0.436},
    TEXTS["var_15_2"]: {"f": lambda x: np.cos(x**2) / (x + 1), "analytic": 0.521},
    TEXTS["var_15_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2.5), "analytic": 0.312},

    # --- Варіант 16 ---
    TEXTS["var_16_1"]: {"f": lambda x: 1 / np.sqrt(x + 2.5), "analytic": 0.354},
    TEXTS["var_16_2"]: {"f": lambda x: (x**2 + 1) * np.sin(x - 0.5), "analytic": 2.154},
    TEXTS["var_16_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 4), "analytic": 0.584},

    # --- Варіант 17 ---
    TEXTS["var_17_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 1), "analytic": 0.436},
    TEXTS["var_17_2"]: {"f": lambda x: x**2 * np.cos(x), "analytic": 0.342},
    TEXTS["var_17_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 + 1), "analytic": 0.385},

    # --- Варіант 18 ---
    TEXTS["var_18_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 1.5), "analytic": 0.569},
    TEXTS["var_18_2"]: {"f": lambda x: np.log10(x**2 + 3) / (2 * x), "analytic": 0.154},
    TEXTS["var_18_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 0.6), "analytic": 0.742},

    # --- Варіант 19 ---
    TEXTS["var_19_1"]: {"f": lambda x: 1 / np.sqrt(0.2 * x + 1), "analytic": 1.071},
    TEXTS["var_19_2"]: {"f": lambda x: np.log10(x**2 + 0.8) / (x - 1), "analytic": 0.642},
    TEXTS["var_19_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 2), "analytic": 0.541},

    # --- Варіант 20 ---
    TEXTS["var_20_1"]: {"f": lambda x: 1 / np.sqrt(2 * x + 1.6), "analytic": 0.260},
    TEXTS["var_20_2"]: {"f": lambda x: np.tan(x**2) / (x + 1), "analytic": 0.278},
    TEXTS["var_20_3"]: {"f": lambda x: 1 / np.sqrt(x**2 - 1), "analytic": 0.612},

    # --- Варіант 21 ---
    TEXTS["var_21_1"]: {"f": lambda x: 1 / np.sqrt(12 * x + 0.5), "analytic": 0.252},
    TEXTS["var_21_2"]: {"f": lambda x: np.sin(x**2 - 1) / (2 * np.sqrt(x)), "analytic": 0.245},
    TEXTS["var_21_3"]: {"f": lambda x: 1 / np.sqrt(1 + 2 * x**2), "analytic": 0.684},

    # --- Варіант 22 ---
    TEXTS["var_22_1"]: {"f": lambda x: 1 / np.sqrt(3 * x - 0.4), "analytic": 0.528},
    TEXTS["var_22_2"]: {"f": lambda x: (x + 1) * np.cos(x**2), "analytic": 0.784},
    TEXTS["var_22_3"]: {"f": lambda x: 1 / np.sqrt(3 + x**2), "analytic": 0.421},

    # --- Варіант 23 ---
    TEXTS["var_23_1"]: {"f": lambda x: 1 / np.sqrt(1.5 * x + 0.2), "analytic": 0.742},
    TEXTS["var_23_2"]: {"f": lambda x: np.sin(x**2 - 0.4) / (x + 2), "analytic": 0.084},
    TEXTS["var_23_3"]: {"f": lambda x: 1 / np.sqrt(0.5 + x**2), "analytic": 0.623},

    # --- Варіант 24 ---
    TEXTS["var_24_1"]: {"f": lambda x: 1 / np.sqrt(0.5 * x + 4), "analytic": 0.812},
    TEXTS["var_24_2"]: {"f": lambda x: (np.sqrt(x) + 1) * np.log10(x + 3), "analytic": 0.412},
    TEXTS["var_24_3"]: {"f": lambda x: 1 / np.sqrt(3 * x**2 - 1), "analytic": 0.384},

    # --- Варіант 25 ---
    TEXTS["var_25_1"]: {"f": lambda x: 1 / np.sqrt(x + 0.8), "analytic": 0.758},
    TEXTS["var_25_2"]: {"f": lambda x: np.log10(x**2 + 1) / (2 * x - 1), "analytic": 0.261},
    TEXTS["var_25_3"]: {"f": lambda x: 1 / np.sqrt(2 + 0.5 * x**2), "analytic": 0.524},

    # --- Варіант 26 ---
    TEXTS["var_26_1"]: {"f": lambda x: 1 / np.sqrt(x + 1.2), "analytic": 0.638},
    TEXTS["var_26_2"]: {"f": lambda x: (np.sqrt(x) + 1) * np.tan(2 * x), "analytic": 0.451},
    TEXTS["var_26_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 3), "analytic": 0.312},

    # --- Варіант 27 ---
    TEXTS["var_27_1"]: {"f": lambda x: 1 / np.sqrt(x + 3), "analytic": 0.669},
    TEXTS["var_27_2"]: {"f": lambda x: np.cos(x) / (x**2 + 1), "analytic": 0.214},
    TEXTS["var_27_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 1), "analytic": 0.932},

    # --- Варіант 28 ---
    TEXTS["var_28_1"]: {"f": lambda x: 1 / np.sqrt(x + 4), "analytic": 0.709},
    TEXTS["var_28_2"]: {"f": lambda x: (x / 2 + 1) * np.sin(x / 2), "analytic": 1.425},
    TEXTS["var_28_3"]: {"f": lambda x: 1 / np.sqrt(2 * x**2 + 1.3), "analytic": 0.442},

    # --- Варіант 29 ---
    TEXTS["var_29_1"]: {"f": lambda x: 1 / np.sqrt(x + 2.5), "analytic": 0.187},
    TEXTS["var_29_2"]: {"f": lambda x: np.log10(x**2 + 1) / (x + 1), "analytic": 0.112},
    TEXTS["var_29_3"]: {"f": lambda x: 1 / np.sqrt(x**2 + 3.2), "analytic": 0.704},

    # --- Власний варіант ---
    TEXTS["custom_variant_name"]: {
        "f": None,
        "analytic": "Н/Д"
    }
}