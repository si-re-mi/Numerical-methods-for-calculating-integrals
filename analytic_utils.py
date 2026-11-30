# analytic_utils.py
import math
import numpy as np

_CACHE = {}

# Вузол та ваги 32-точкової квадратури Гаусса-Лежандра на [-1, 1]
_GAUSS_NODES, _GAUSS_WEIGHTS = np.polynomial.legendre.leggauss(32)


def compute_reference_integral(f, a, b, cache_key=None, subintervals=64):
    """
    Обчислює еталонне значення визначеного інтеграла f(x) на [a, b]
    за допомогою складеної квадратури Гаусса-Лежандра на базі numpy.
    Повертає float або None у разі помилки чи розриву.
    """
    if f is None or a is None or b is None:
        return None

    a = float(a)
    b = float(b)

    key = (cache_key, a, b) if cache_key is not None else None
    if key in _CACHE:
        return _CACHE[key]

    try:
        edges = np.linspace(a, b, subintervals + 1)
        left = edges[:-1, None]
        right = edges[1:, None]
        half_len = 0.5 * (right - left)
        mid = 0.5 * (right + left)

        x_pts = mid + half_len * _GAUSS_NODES[None, :]
        with np.errstate(divide="ignore", invalid="ignore"):
            y_pts = np.asarray(f(x_pts), dtype=float)

        if y_pts.shape != x_pts.shape:
            # Якщо функція не векторизована (наприклад, власна формула через math)
            flat_vals = [float(f(float(x))) for x in x_pts.ravel()]
            y_pts = np.array(flat_vals, dtype=float).reshape(x_pts.shape)

        if not np.all(np.isfinite(y_pts)):
            result = None
        else:
            integral = float(np.sum(half_len[:, 0] * (y_pts @ _GAUSS_WEIGHTS)))
            result = integral if math.isfinite(integral) else None
    except Exception:
        result = None

    if key is not None:
        _CACHE[key] = result
    return result


def format_analytic_value(f, a, b, cache_key=None, fallback="Н/Д", decimals=6):
    """Повертає відформатоване еталонне значення або fallback ('Н/Д')."""
    val = compute_reference_integral(f, a, b, cache_key=cache_key)
    if val is None:
        return fallback
    return f"{val:.{decimals}f}"