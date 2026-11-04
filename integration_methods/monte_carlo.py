# Метод Монте-Карло для обчислення інтегралів
import numpy as np

def monte_carlo_method(f, a, b, n):
    """Обчислює наближену площу під кривою f на відрізку [a, b] методом Монте-Карло з n випадковими точками."""
    if n <= 0:
        raise ValueError("Кількість випадкових точок повинна бути додатною.")
    
    # Генеруємо n випадкових точок у відрізку [a, b]
    random_points = np.random.uniform(a, b, n)
    
    # Обчислюємо значення функції в цих точках
    function_values = f(random_points)
    
    # Обчислюємо середнє значення функції та множимо на довжину відрізка
    average_value = np.mean(function_values)
    area_estimate = average_value * (b - a)
    
    return area_estimate