# export_utils.py
import math
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from matplotlib.figure import Figure

from functions import VARIANTS
from lang.lang_ua import TEXTS


def save_results_to_file(tree):
    """Зберігає поточні дані з таблиці Treeview у текстовий файл з урахуванням локалізації."""
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt"), ("CSV Files", "*.csv"), ("All Files", "*.*")],
        title=TEXTS["save_file_title"],
    )
    if not file_path:
        return

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            columns = tree["columns"]
            headers = [tree.heading(col, "text") for col in columns]
            f.write("\t".join(headers) + "\n")
            f.write("-" * 60 + "\n")

            for row_id in tree.get_children():
                row_values = tree.item(row_id, "values")
                f.write("\t".join(map(str, row_values)) + "\n")

        messagebox.showinfo(TEXTS["save_success_title"], TEXTS["save_success_msg"])
    except Exception as e:
        messagebox.showerror(TEXTS["save_error_title"], f"{str(e)}")


def _eval_custom_function(expr_str):
    """Повертає векторизовану функцію f(x) для користувацької формули."""
    safe_ns = {
        "__builtins__": {},
        "np": np,
        "math": math,
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "log": np.log,
        "log10": np.log10,
        "exp": np.exp,
        "sqrt": np.sqrt,
    }

    def f(x):
        local_ns = dict(safe_ns)
        local_ns["x"] = x
        return eval(expr_str, local_ns)

    return f


class EmbeddedGraphPanel:
    """Вбудована панель візуалізації чисельних методів усередині головного вікна."""

    def __init__(self, parent):
        self.frame = ttk.Frame(parent)
        self.frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.figure = Figure(figsize=(8, 4.5), dpi=100)
        self.ax = self.figure.add_subplot(111)

        self.canvas = FigureCanvasTkAgg(self.figure, master=self.frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        toolbar = NavigationToolbar2Tk(self.canvas, self.frame)
        toolbar.update()

        self._draw_empty()

    def _draw_empty(self):
        self.ax.clear()
        self.ax.set_title(TEXTS.get("graph_default_title", "Графік методу інтегрування"))
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("f(x)")
        self.ax.axhline(0, color="black", linewidth=0.9, linestyle="--")
        self.ax.axvline(0, color="black", linewidth=0.9, linestyle="--")
        self.ax.grid(True, linestyle=":", alpha=0.6)
        self.canvas.draw()

    def plot_method(self, a, b, selected_variant, custom_str, n_points, method_key):
        """Малює функцію та геометричну інтерпретацію обраного методу на вбудованому полотні."""
        if a >= b:
            messagebox.showerror(TEXTS["error_bounds_title"], TEXTS["error_bounds_msg"])
            return

        if n_points < 1:
            messagebox.showerror(TEXTS["error_plot_title"], TEXTS["error_plot_message_2"])
            return

        if n_points % 1 != 0:
            messagebox.showerror(TEXTS["error_plot_title"], TEXTS["error_plot_message_3"])
            return


        if selected_variant == TEXTS["custom_variant_name"]:
            if not custom_str.strip():
                raise ValueError(TEXTS.get("error_expr_message", "Порожня формула функції."))
            f = _eval_custom_function(custom_str)
            title_base = f"{TEXTS['custom_variant_name']}: {custom_str}"
        elif selected_variant in VARIANTS:
            f = VARIANTS[selected_variant]["f"]
            title_base = selected_variant
        else:
            return

        padding = (b - a) * 0.2 if b != a else 1.0
        x_smooth = np.linspace(a - padding, b + padding, 400)
        with np.errstate(divide="ignore", invalid="ignore"):
            y_smooth = f(x_smooth)

        dx = max((b - a) * 0.05, 1e-4)
        x_smooth = np.linspace(a - dx, b + dx, 400)
        with np.errstate(divide="ignore", invalid="ignore"):
            y_smooth = np.asarray(f(x_smooth), dtype=float)

        y_clean = np.where(np.isfinite(y_smooth), y_smooth, np.nan)
        if y_clean.size > 2:
            jumps = np.abs(np.diff(y_clean))
            med_jump = np.nanmedian(jumps) if np.any(np.isfinite(jumps)) else 1.0
            threshold = max(20.0 * (med_jump if np.isfinite(med_jump) and med_jump > 0 else 1.0), 50.0)
            bad_idx = np.where(jumps > threshold)[0] + 1
            y_clean[bad_idx] = np.nan

        self.ax.clear()
        self.ax.plot(
            x_smooth,
            y_clean,
            label=TEXTS.get("graph_legend_fx", "f(x)"),
            color="navy",
            linewidth=2.2,
            zorder=3,
        )
        self.ax.axhline(0, color="black", linewidth=0.9, linestyle="--")
        self.ax.axvline(0, color="black", linewidth=0.9, linestyle="--")

        h = (b - a) / n_points

        if method_key == "rectangles":
            x_rect = a + np.arange(n_points) * h
            with np.errstate(divide="ignore", invalid="ignore"):
                y_rect = np.asarray(f(x_rect), dtype=float)

            self.ax.bar(
                x_rect,
                y_rect,
                width=h,
                align="edge",
                color="skyblue",
                edgecolor="blue",
                alpha=0.5,
                label=f"{TEXTS['method_rectangles']} (N={n_points})",
                zorder=2,
            )
            method_label = f"{TEXTS['method_rectangles']} (N = {n_points})"

        elif method_key == "trapezoids":
            x_trap = np.linspace(a, b, n_points + 1)
            with np.errstate(divide="ignore", invalid="ignore"):
                y_trap = np.asarray(f(x_trap), dtype=float)

            for i in range(n_points):
                self.ax.fill_between(
                    [x_trap[i], x_trap[i + 1]],
                    [0, 0],
                    [y_trap[i], y_trap[i + 1]],
                    color="lightgreen",
                    edgecolor="green",
                    alpha=0.5,
                    label=TEXTS["method_trapezoid"] if i == 0 else "",
                    zorder=2,
                )
            method_label = f"{TEXTS['method_trapezoid']} (N = {n_points})"

        else:
            samples = n_points
            x_mc = np.random.uniform(a, b, samples)
            x_curve = np.linspace(a, b, 200)
            with np.errstate(divide="ignore", invalid="ignore"):
                y_curve = np.asarray(f(x_curve), dtype=float)
                y_mc = np.asarray(f(x_mc), dtype=float)

            valid_curve = y_curve[np.isfinite(y_curve)]
            if valid_curve.size:
                q_low, q_high = np.percentile(valid_curve, [5, 95])
                y_min = min(0.0, float(q_low))
                y_max = float(q_high) * 1.1 if q_high > 0 else float(q_high) + 1.0
            else:
                y_min, y_max = 0.0, 1.0
            if y_max <= y_min:
                y_max = y_min + 1.0
            y_pts = np.random.uniform(y_min, y_max, samples)

            y_curve_plot = np.where(np.isfinite(y_curve), y_curve, np.nan)
            self.ax.fill_between(
                x_curve,
                y_curve_plot,
                color="orange",
                alpha=0.25,
                label=TEXTS.get("graph_legend_mc_area", "Площа під кривою"),
                zorder=1,
            )
            self.ax.scatter(
                x_mc,
                y_pts,
                color="purple",
                s=16,
                alpha=0.75,
                label=TEXTS["random_points"],
                zorder=4,
            )
            under_curve = (y_pts >= 0) & np.isfinite(y_mc) & (y_pts <= y_mc)
            if np.any(under_curve):
                self.ax.scatter(
                    x_mc[under_curve],
                    y_pts[under_curve],
                    color="crimson",
                    s=18,
                    alpha=0.85,
                    zorder=5,
                )
            method_label = f"{TEXTS['method_monte_carlo']} ({TEXTS['plot_points']} = {samples})"

        finite_y = y_clean[np.isfinite(y_clean)]
        if finite_y.size > 0:
            y_low, y_high = np.percentile(finite_y, [5, 95])
            if y_high > y_low:
                pad_y = 0.15 * (y_high - y_low)
                self.ax.set_ylim(y_low - pad_y, y_high + pad_y)

        self.ax.set_xlim(a - dx, b + dx)
        self.ax.set_title(f"{title_base}\n{method_label}")
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("f(x)")
        self.ax.grid(True, linestyle=":", alpha=0.6)
        self.figure.subplots_adjust(bottom=0.22)
        self.ax.legend(
            loc="upper center",
            bbox_to_anchor=(0.5, -0.12),
            ncol=3,
            frameon=True,
        )
        self.canvas.draw()


def plot_function_graph(
    entry_a,
    entry_b,
    variant_combobox,
    entry_custom,
    graph_panel=None,
    notebook=None,
    graph_tab=None,
    method_combobox=None,
    n_spinbox=None,
):
    """
    Малює графік у вбудованій панелі `EmbeddedGraphPanel` (якщо передано),
    або створює полотно всередині поточного контейнера без спливаючих діалогів.
    """
    try:
        a = float(entry_a.get())
        b = float(entry_b.get())
        selected_variant = variant_combobox.get()
        custom_str = entry_custom.get() if entry_custom is not None else ""

        method_map = {
            TEXTS["method_rectangles"]: "rectangles",
            TEXTS["method_trapezoid"]: "trapezoids",
            TEXTS["method_monte_carlo"]: "monte_carlo",
        }
        selected_method_text = method_combobox.get() if method_combobox is not None else TEXTS["method_rectangles"]
        method_key = method_map.get(selected_method_text, "rectangles")

        try:
            n_points = int(n_spinbox.get()) if n_spinbox is not None else 10
        except (TypeError, ValueError):
            n_points = 10

        if graph_panel is None:
            parent = graph_tab if graph_tab is not None else entry_a.winfo_toplevel()
            graph_panel = EmbeddedGraphPanel(parent)

        graph_panel.plot_method(a, b, selected_variant, custom_str, n_points, method_key)

        if notebook is not None and graph_tab is not None:
            notebook.select(graph_tab)

    except Exception as e:
        messagebox.showerror(TEXTS["error_plot_title"], f"{TEXTS['error_plot_message']}{str(e)}")