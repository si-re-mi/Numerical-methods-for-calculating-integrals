# validators.py
import numpy as np
from tkinter import messagebox
from lang.lang_ua import TEXTS


def validate_boundaries_and_domain(a, b, f=None):
    """Перевіряє межі та область визначення функції на відрізку."""
    if not np.isfinite(a) or not np.isfinite(b):
        messagebox.showerror(TEXTS["error_bounds_title"], TEXTS["error_bounds_msg"])
        return False

    if a >= b:
        messagebox.showerror(
            TEXTS["error_bounds_title"],
            f"{TEXTS['error_bounds_msg']} ({a} >= {b})",
        )
        return False

    if f is None:
        return True

    try:
        # Перевіряємо кінці окремо: невизначеність саме на межі означає вихід за ОДЗ.
        with np.errstate(divide="ignore", invalid="ignore"):
            endpoint_values = np.asarray([f(float(a)), f(float(b))], dtype=float)
        if not np.all(np.isfinite(endpoint_values)):
            raise ValueError("Функція невизначена на межах відрізка.")

        # Ізольований розрив всередині дозволяємо, але переважно невизначену область блокуємо.
        x = np.linspace(a, b, 257)
        with np.errstate(divide="ignore", invalid="ignore"):
            y = np.asarray(f(x), dtype=float)

        if y.shape == ():
            y = np.full(x.shape, float(y))
        if y.shape != x.shape:
            y = np.asarray([float(f(float(point))) for point in x], dtype=float)

        finite_ratio = np.mean(np.isfinite(y))
        if finite_ratio < 0.90:
            raise ValueError("Функція невизначена на переважній частині відрізка.")
    except Exception as exc:
        messagebox.showerror(
            TEXTS["error_domain_title"],
            f"{TEXTS['error_domain_msg']} {exc}",
        )
        return False

    return True