import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

def lorenz_equations(state, t, sigma, rho, beta):
    """
    Defines the differential equations of the Lorenz system.
    """
    x, y, z = state
    dxdt = sigma * (y - x)
    dydt = x * (rho - z) - y
    dzdt = x * y - beta * z
    return [dxdt, dydt, dzdt]

# Original Lorenz parameters
sigma = 10.0
rho = 28.0
beta = 8.0 / 3.0

# Initial conditions
initial_state = [1.0, 1.0, 1.0]

# Time interval
t = np.linspace(0, 50, 10000)

# Numerical solution
solution = odeint(lorenz_equations, initial_state, t, args=(sigma, rho, beta))

# Extracting coordinates
x_sol = solution[:, 0]
y_sol = solution[:, 1]
z_sol = solution[:, 2]

# 3D Phase Space Plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.plot(x_sol, y_sol, z_sol, lw=0.5, color='blue')

ax.set_xlabel("X Axis")
ax.set_ylabel("Y Axis")
ax.set_zlabel("Z Axis")
ax.set_title("Lorenz Attractor (Phase Space)")

plt.show()