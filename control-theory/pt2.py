import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Параметры колебательного звена
K = 1.0          # коэффициент усиления
omega0 = 5.0     # собственная частота (рад/с)
xi = 0.3         # коэффициент демпфирования (0 < xi < 1 - колебательный режим)

# Передаточная функция колебательного звена:
# W(s) = K * omega0^2 / (s^2 + 2*xi*omega0*s + omega0^2)
num = [K * omega0**2]                    # числитель
den = [1, 2*xi*omega0, omega0**2]        # знаменатель: s² + 2ξω₀ s + ω₀²

sys = signal.TransferFunction(num, den)

# Время для переходного процесса (выбираем с запасом, чтобы увидеть затухание)
t_end = 3 * (4 / (xi * omega0))  # время регулирования с запасом
t = np.linspace(0, t_end, 2000)

# Переходная характеристика (единичный скачок)
t, y = signal.step(sys, T=t)

# Создание графика
plt.figure(figsize=(10, 6))
plt.plot(t, y, 'b-', linewidth=2, label='Переходная характеристика')

# Дополнительные элементы оформления
plt.axhline(y=K, color='r', linestyle='--', alpha=0.5, label=f'Установившееся значение (K={K})')

# Верхняя и нижняя границы 5% допуска
plt.axhline(y=K * 1.05, color='gray', linestyle=':', alpha=0.5, label='5% допуск')
plt.axhline(y=K * 0.95, color='gray', linestyle=':', alpha=0.5)

# Отмечаем перерегулирование
y_max = np.max(y)
t_max = t[np.argmax(y)]
overshoot = (y_max - K) / K * 100
plt.plot(t_max, y_max, 'ro', markersize=6, label=f'Перерегулирование: {overshoot:.1f}%')

# Настройки графика
plt.grid(True, linestyle='--', alpha=0.7)
plt.xlabel('Время (с)', fontsize=12)
plt.ylabel('Выход', fontsize=12)
plt.title(f'Переходная характеристика колебательного звена\nω₀={omega0} рад/с, ξ={xi}, K={K}', fontsize=14)
plt.legend(loc='best')
plt.xlim([0, t_end])

# Добавляем текстовую информацию на график
info_text = f'Параметры:\n'
info_text += f'ξ = {xi}\n'
info_text += f'ω₀ = {omega0} рад/с\n'
info_text += f'Перерегулирование σ = {overshoot:.1f}%\n'
info_text += f'Время регулирования (5%): ~{4/(xi*omega0):.2f} с'

plt.text(0.02, 0.95, info_text, transform=plt.gca().transAxes,
         fontsize=10, verticalalignment='top',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.show()

# Вывод в консоль
print(f"Параметры колебательного звена:")
print(f"  • Коэффициент усиления K = {K}")
print(f"  • Собственная частота ω₀ = {omega0} рад/с")
print(f"  • Коэффициент демпфирования ξ = {xi}")
print(f"\nХарактеристики переходного процесса:")
print(f"  • Перерегулирование σ = {overshoot:.1f}%")
print(f"  • Время первого максимума t_max = {t_max:.3f} с")
print(f"  • Время регулирования (5%): ~{4/(xi*omega0):.2f} с")
print(f"  • Частота колебаний: {omega0*np.sqrt(1-xi**2):.2f} рад/с")
print(f"  • Период колебаний: {2*np.pi/(omega0*np.sqrt(1-xi**2)):.3f} с")