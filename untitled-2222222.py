import numpy as np
import matplotlib.pyplot as plt

f = 4.5e9  
ratio = 2.7  

c = 3e8  
mu0 = 4 * np.pi * 1e-7
eps0 = 8.854e-12
Z0 = np.sqrt(mu0 / eps0)

lam = c / f  
l = ratio * lam / 2  
k = 2 * np.pi / lam 

theta = np.linspace(0, np.pi, 361)
phi = 0 

def F_pattern(theta):
    num = np.cos(k * l * np.cos(theta)) - np.cos(k * l)
    den = np.sin(theta)
    den = np.where(den == 0, 1e-12, den)
    F = num / den
    F_max = np.max(np.abs(F))
    return F / F_max

F_vals = F_pattern(theta)

def calculate_Dmax():
    integrand = F_vals**2 * np.sin(theta)
    integral = np.trapz(integrand, theta)
    integral_total = 2 * np.pi * integral
    Dmax = 4 * np.pi / integral_total
    return Dmax

Dmax = calculate_Dmax()
D_vals = F_vals**2 * Dmax

print(f"Максимальный КНД Dmax = {Dmax:.4f} раз")
print(f"Максимальный КНД Dmax = {10*np.log10(Dmax):.4f} дБ")

fig, axs = plt.subplots(2, 2, figsize=(12, 10))

axs[0, 0].plot(np.degrees(theta), D_vals, 'b', label='Аналитический расчёт')
axs[0, 0].set_xlabel('θ, градусы')
axs[0, 0].set_ylabel('D(θ), разы')
axs[0, 0].set_title('КНД в декартовой системе')
axs[0, 0].grid()
axs[0, 0].legend()

axs[0, 1].plot(np.degrees(theta), 10*np.log10(D_vals), 'r')
axs[0, 1].set_xlabel('θ, градусы')
axs[0, 1].set_ylabel('D(θ), дБ')
axs[0, 1].set_title('КНД в декартовой системе (дБ)')
axs[0, 1].grid()

axs[1, 0] = plt.subplot(2, 2, 3, projection='polar')
axs[1, 0].plot(theta, D_vals, 'g', label='Аналитический расчёт')
axs[1, 0].set_title('КНД в полярной системе')
axs[1, 0].grid(True)
axs[1, 0].legend()

axs[1, 1] = plt.subplot(2, 2, 4, projection='polar')
axs[1, 1].plot(theta, 10*np.log10(D_vals), 'm')
axs[1, 1].set_title('КНД в полярной системе (дБ)')
axs[1, 1].grid(True)

plt.tight_layout()
plt.show()