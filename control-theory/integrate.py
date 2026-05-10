import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

K = 3.0

num = [K]
den = [1, 0]

sys = signal.TransferFunction(num, den)

t = np.linspace(0, 5, 1000)

t_out, y_out = signal.step(sys, T=t)

plt.figure(figsize=(10, 6))
plt.plot(t_out, y_out, 'b-', linewidth=2, label='Выход y(t)')

y_theory = K * t
plt.plot(t, y_theory, 'r--', linewidth=1.5, alpha=0.7, label=f'Теория: y(t) = {K}·t')

u = np.ones_like(t)
plt.plot(t, u, 'g--', linewidth=1.5, alpha=0.7, label='Вход u(t) (ступенька)')

plt.xlabel('Время (с)', fontsize=12)
plt.ylabel('Сигнал', fontsize=12)
plt.title(f'Интегрирующее звено (интегратор): W(s) = {K}/s', fontsize=14)
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend(fontsize=11)
plt.ylim(0, max(y_out) + 1)

plt.tight_layout()
plt.show()