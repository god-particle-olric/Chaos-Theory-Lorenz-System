import numpy as np
import matplotlib.pyplot as plt

def logistic_map(r, x):
    """Logistic map difference equation"""
    return r * x * (1 - x)

# Parameter range (r = 2.5 to 4.0)
r_values = np.linspace(2.5, 4.0, 10000)
# Numerical iteration parameters
iterations = 1000
last_values = 100  # Steady-state values to plot

# Initial population ratio
x = 1e-5 * np.ones_like(r_values)

fig, ax = plt.subplots(figsize=(12, 8))

# Initial iterations for the system to settle (Transients)
for i in range(iterations):
    x = logistic_map(r_values, x)
    
    # Plot only the last 100 iterations (steady state)
    if i >= (iterations - last_values):
        ax.plot(r_values, x, ',k', alpha=0.25)

ax.set_xlim(2.5, 4.0)
ax.set_title("Logistic Map: Bifurcation Diagram")
ax.set_xlabel("Growth Rate (r)")
ax.set_ylabel("Steady Population (x*)")

plt.show()