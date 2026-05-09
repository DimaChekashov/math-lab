import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

K = 2.0
T = 3.0

sys = signal.TransferFunction([K], [T, 1])
t, y = signal.step(sys, T=np.linspace(0, 20, 1000))

plt.plot(t, y)
plt.grid(True)
plt.xlabel('Время (с)')
plt.ylabel('Выход')
plt.title('Апериодическое звено')
plt.show()