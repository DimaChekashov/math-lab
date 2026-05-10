import numpy as np
import matplotlib.pyplot as plt
import control as ctrl

# Передаточная функция W(s) = 5 / (s + 2)
num = [5]      # числитель: 5
den = [1, 2]   # знаменатель: s + 2
sys = ctrl.TransferFunction(num, den)

print("Система:", sys)

# Время для переходного процесса
t = np.linspace(0, 5, 1000)

# 1. Временная характеристика (переходный процесс на единичный скачок)
t, y = ctrl.step_response(sys, t)

# Частотные характеристики
omega = np.logspace(-2, 2, 1000)  # частоты от 0.01 до 100 рад/с

# 2. АЧХ, ФЧХ и АФЧХ
freq_resp = ctrl.frequency_response(sys, omega)
mag = freq_resp.magnitude
phase = freq_resp.phase  # в радианах
omega_out = freq_resp.omega
mag_db = 20 * np.log10(mag)

# 3. АФЧХ (получаем комплексный коэффициент передачи)
real = mag * np.cos(phase)
imag = mag * np.sin(phase)

# 4. Запасы устойчивости
gm, pm, Wcg, Wcp = ctrl.margin(sys)

# Создание фигуры с 9 подграфиками
fig = plt.figure(figsize=(15, 12))

# --- График 1: Переходный процесс (Step Response) ---
ax1 = plt.subplot(3, 3, 1)
ax1.plot(t, y, 'b-', linewidth=2)
ax1.grid(True, linestyle='--', alpha=0.7)
ax1.set_xlabel('Время (с)')
ax1.set_ylabel('Выход')
ax1.set_title('Переходная характеристика\n(единичный скачок)')
ax1.set_xlim([0, t[-1]])

# --- График 2: АЧХ (ЛАЧХ) ---
ax2 = plt.subplot(3, 3, 2)
ax2.semilogx(omega_out, mag_db, 'r-', linewidth=2)
ax2.grid(True, linestyle='--', alpha=0.7)
ax2.set_xlabel('Частота (рад/с)')
ax2.set_ylabel('|W(jω)| (дБ)')
ax2.set_title('АЧХ (ЛАЧХ)')
ax2.axhline(y=0, color='k', linestyle='-', alpha=0.3)

# --- График 3: ФЧХ (ЛФЧХ) ---
ax3 = plt.subplot(3, 3, 3)
ax3.semilogx(omega_out, phase * 180/np.pi, 'g-', linewidth=2)
ax3.grid(True, linestyle='--', alpha=0.7)
ax3.set_xlabel('Частота (рад/с)')
ax3.set_ylabel('Φ(ω) (градусы)')
ax3.set_title('ФЧХ (ЛФЧХ)')
ax3.axhline(y=-90, color='k', linestyle='--', alpha=0.3, label='-90° (асимптота)')
ax3.set_ylim([-100, 10])
ax3.legend(fontsize=9)

# --- График 4: АФЧХ (Найквист) ---
ax4 = plt.subplot(3, 3, 4)
ax4.plot(real, imag, 'b-', linewidth=2)
ax4.grid(True, linestyle='--', alpha=0.7)
ax4.set_xlabel('Re(W(jω))')
ax4.set_ylabel('Im(W(jω))')
ax4.set_title('АФЧХ (Годограф Найквиста)')
ax4.axhline(y=0, color='k', linestyle='-', alpha=0.3)
ax4.axvline(x=0, color='k', linestyle='-', alpha=0.3)
ax4.set_aspect('equal', adjustable='box')

# Важная точка (-1, j0)
ax4.plot(-1, 0, 'ro', markersize=8, label='Критическая точка (-1, j0)')

# Стрелка направления роста частоты
if len(real) > 2:
    ax4.annotate('ω=0', xy=(real[0], imag[0]), xytext=(real[0]-0.5, imag[0]-0.3),
                 arrowprops=dict(arrowstyle='->', lw=1), fontsize=9)
    ax4.annotate('ω→∞', xy=(real[-1], imag[-1]), xytext=(real[-1]-0.5, imag[-1]-0.3),
                 arrowprops=dict(arrowstyle='->', lw=1), fontsize=9)

ax4.legend()

# --- График 5: ЛАЧХ + ЛФЧХ вместе (Bode диаграмма) ---
ax5 = plt.subplot(3, 3, 5)
ax5.semilogx(omega_out, mag_db, 'r-', linewidth=2, label='ЛАЧХ (дБ)')
ax5.set_xlabel('Частота (рад/с)')
ax5.set_ylabel('ЛАЧХ (дБ)', color='r')
ax5.tick_params(axis='y', labelcolor='r')
ax5.grid(True, linestyle='--', alpha=0.7)
ax5.axhline(y=0, color='k', linestyle='-', alpha=0.2)
ax5.set_ylim([-30, 10])
ax5.legend(loc='upper left')

ax5_phase = ax5.twinx()
ax5_phase.semilogx(omega_out, phase * 180/np.pi, 'g-', linewidth=2, label='ЛФЧХ (град)')
ax5_phase.set_ylabel('ЛФЧХ (градусы)', color='g')
ax5_phase.tick_params(axis='y', labelcolor='g')
ax5_phase.set_ylim([-100, 10])
ax5_phase.legend(loc='upper right')
ax5.set_title('Совмещённые ЛАЧХ и ЛФЧХ (диаграмма Боде)')

# --- График 6: Информация о запасах устойчивости ---
ax6 = plt.subplot(3, 3, 6)
ax6.axis('off')  # Пустой график для текста

# Формирование текстовой информации
if np.isinf(gm):
    gm_text = "∞ (бесконечность)"
else:
    gm_text = f"{gm:.2f}"

info_text = f"""Запасы устойчивости (аналитические):

Пояснение для звена 1-го порядка:
Передаточная функция: W(s) = 5 / (s + 2)
Коэффициент усиления: 2.5
Постоянная времени: 0.5 с

Аналитические расчёты:
• Запас по амплитуде (GM):     {gm_text}
• Запас по фазе (PM):          {pm:.2f}° при частоте среза {Wcp:.2f} рад/с
• Частота, где фаза = -180°:   {Wcg:.2f} рад/с

Вывод: Звено 1-го порядка всегда устойчиво при K > 0.
АФЧХ всегда находится в правой полуплоскости и не охватывает
точку (-1, j0), поэтому запасы устойчивости бесконечны.
"""

ax6.text(0.1, 0.5, info_text, transform=ax6.transAxes,
         fontsize=10, verticalalignment='center',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# --- График 7: Увеличенный годограф Найквиста около критической точки ---
ax7 = plt.subplot(3, 3, 7)
# Ограничиваем область для наглядности
near_point = np.where(np.abs(real + 1) < 0.5)[0]
if len(near_point) > 5:
    real_near = real[near_point]
    imag_near = imag[near_point]
else:
    real_near, imag_near = real, imag
    
ax7.plot(real_near, imag_near, 'b-', linewidth=2)
ax7.plot(-1, 0, 'ro', markersize=8)
ax7.grid(True, linestyle='--', alpha=0.7)
ax7.set_xlabel('Re(W(jω))')
ax7.set_ylabel('Im(W(jω))')
ax7.set_title('Годограф Найквиста (увеличенно)\nв районе критической точки')
ax7.set_aspect('equal', adjustable='box')
ax7.axhline(y=0, color='k', linestyle='-', alpha=0.3)
ax7.axvline(x=0, color='k', linestyle='-', alpha=0.3)
# Автоматическое масштабирование вокруг -1
ax7.set_xlim([-2.5, 1])
ax7.set_ylim([-1.5, 1.5])

# --- График 8: Импульсная характеристика ---
t_imp, y_imp = ctrl.impulse_response(sys, t)
ax8 = plt.subplot(3, 3, 8)
ax8.plot(t_imp, y_imp, 'purple', linewidth=2)
ax8.grid(True, linestyle='--', alpha=0.7)
ax8.set_xlabel('Время (с)')
ax8.set_ylabel('Выход')
ax8.set_title('Импульсная характеристика (δ-функция)')

# --- График 9: Полюса и нули на комплексной плоскости ---
ax9 = plt.subplot(3, 3, 9)
poles = ctrl.poles(sys)
zeros = ctrl.zeros(sys)
ax9.plot(np.real(zeros), np.imag(zeros), 'go', markersize=8, label='Нули (o)', linewidth=2)
ax9.plot(np.real(poles), np.imag(poles), 'rx', markersize=10, label='Полюса (x)', linewidth=2)
ax9.grid(True, linestyle='--', alpha=0.7)
ax9.axhline(y=0, color='k', linestyle='-', alpha=0.3)
ax9.axvline(x=0, color='k', linestyle='-', alpha=0.3)
ax9.set_xlabel('Re')
ax9.set_ylabel('Im')
ax9.set_title('Полюса и нули на s-плоскости')
ax9.legend()
ax9.set_aspect('equal', adjustable='box')
# Масштабируем для лучшего отображения
xlim = max(abs(np.real(poles[0])), 1) * 1.5
ax9.set_xlim([-xlim, xlim])
ax9.set_ylim([-xlim, xlim])

plt.suptitle('Анализ динамического звена 1-го порядка\nW(s) = 5 / (s + 2)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()

# Дополнительный вывод в консоль
print("\n" + "="*60)
print(f"Полюса системы: {ctrl.poles(sys)}")
print(f"Нули системы: {ctrl.zeros(sys)}")
print(f"Запас по амплитуде (Gain margin): {gm} (для звена 1-го порядка - бесконечность)")
print(f"Запас по фазе (Phase margin): {pm:.2f} градусов")
print(f"Частота среза (Gain crossover): {Wcp:.2f} рад/с")
print(f"Частота, где фаза = -180° (Phase crossover): {Wcg:.2f} рад/с")
print("="*60)

# Альтернативный способ построения годографа Найквиста с помощью nyquist_plot
print("\nПостроение альтернативного годографа Найквиста...")
plt.figure(figsize=(8, 6))
ctrl.nyquist_plot(sys, omega)
plt.title('Годограф Найквиста (стандартный метод)')
plt.grid(True, linestyle='--', alpha=0.7)
plt.show()