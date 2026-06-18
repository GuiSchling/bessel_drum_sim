import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from scipy.special import jn, jn_zeros


n = 2  
m = 4  


zeros = jn_zeros(n, m)
k = zeros[m - 1]  ero

tensao = 200.0 #N/m
densidade = 1 #kg/m²

c = np.sqrt(tensao/densidade)           # Velocidade da onda na membrana [m/s]
omega = k * c     # Frequência angular temporal (\omega = k * c)


num_r = 50
num_theta = 100

r = np.linspace(0, 1, num_r)
theta = np.linspace(0, 2 * np.pi, num_theta)
R, Theta = np.meshgrid(r, theta)


X = R * np.cos(Theta)
Y = R * np.sin(Theta)


fig = plt.figure(figsize=(8, 6))
ax = fig.add_subplot(111, projection='3d')


ax.set_zlim(-1.0, 1.0)
ax.axis('off')  


titulo = ax.set_title(f'Vibração do Tambor 2D - Modo ({n}, {m})', fontsize=12)


Z_inicial = jn(n, k * R) * np.cos(n * Theta) * np.cos(0)
wframe = ax.plot_surface(X, Y, Z_inicial, cmap='coolwarm', edgecolor='none', vmin=-0.5, vmax=0.5)


C = [0.8, 0.3, 0.1]  
d = [0.0, 0.0, 0.0]  


def update(frame):
    global wframe
    wframe.remove()
    t = frame * 0.02
    
    
    Z_total = np.zeros_like(R)
    
    
    for idx, m_atual in enumerate([1, 2, 3]):
        
        k_atual = jn_zeros(0, m_atual)[m_atual - 1]
        omega_atual = k_atual * c
        
        
        termo_temporal = C[idx] * np.cos(omega_atual * t) + d[idx] * np.sin(omega_atual * t)
        termo_espacial = jn(0, k_atual * R)
        
        
        Z_total += termo_espacial * termo_temporal
        
    wframe = ax.plot_surface(X, Y, Z_total, cmap='coolwarm', edgecolor='none')
    return wframe,


ani = animation.FuncAnimation(fig, update, frames=200, interval=30, blit=False)

plt.show()