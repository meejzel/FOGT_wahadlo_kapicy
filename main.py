import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# Parametry wahadła
L1, L2 = 1.0, 1.0  # Długości prętów
m1, m2 = 1.0, 1.0  # Masy obiektów
g = 9.81           # Przyspieszenie grawitacyjne

# Początkowe warunki
theta1 = np.pi / 2  # Kąt początkowy pierwszego wahadła
theta2 = np.pi / 4  # Kąt początkowy drugiego wahadła
omega1 = 0.0        # Początkowa prędkość kątowa pierwszego wahadła
omega2 = 0.0        # Początkowa prędkość kątowa drugiego wahadła

# Czas symulacji
dt = 0.01  # Krok czasowy
T = 20     # Całkowity czas symulacji

# Funkcja obliczająca pochodne równania ruchu
def derivatives(state, t):
    theta1, omega1, theta2, omega2 = state

    delta_theta = theta2 - theta1
    den1 = (m1 + m2) * L1 - m2 * L1 * np.cos(delta_theta) ** 2
    den2 = (L2 / L1) * den1

    dtheta1 = omega1
    domega1 = ((m2 * L1 * omega1 ** 2 * np.sin(delta_theta) * np.cos(delta_theta)
                + m2 * g * np.sin(theta2) * np.cos(delta_theta)
                + m2 * L2 * omega2 ** 2 * np.sin(delta_theta)
                - (m1 + m2) * g * np.sin(theta1)) / den1)

    dtheta2 = omega2
    domega2 = ((-m2 * L2 * omega2 ** 2 * np.sin(delta_theta) * np.cos(delta_theta)
                + (m1 + m2) * g * np.sin(theta1) * np.cos(delta_theta)
                - (m1 + m2) * L1 * omega1 ** 2 * np.sin(delta_theta)
                - (m1 + m2) * g * np.sin(theta2)) / den2)

    return dtheta1, domega1, dtheta2, domega2

# Inicjalizacja stanu
state = [theta1, omega1, theta2, omega2]
states = [state]

# Symulacja
times = np.arange(0, T, dt)
for t in times[:-1]:
    dstate = derivatives(state, t)
    state = [state[i] + dt * dstate[i] for i in range(4)]
    states.append(state)

# Wyodrębnienie pozycji
x1 = L1 * np.sin([s[0] for s in states])
y1 = -L1 * np.cos([s[0] for s in states])

x2 = x1 + L2 * np.sin([s[2] for s in states])
y2 = y1 - L2 * np.cos([s[2] for s in states])

# Animacja
fig, ax = plt.subplots()
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
ax.grid()

line, = ax.plot([], [], 'o-', lw=2)

def update(frame):
    line.set_data([0, x1[frame], x2[frame]],
                  [0, y1[frame], y2[frame]])
    return line,

ani = animation.FuncAnimation(fig, update, frames=len(times), interval=dt * 1000, blit=True)

plt.show()

