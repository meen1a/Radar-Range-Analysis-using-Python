import numpy as np
import matplotlib.pyplot as plt

# Define constants
pi = np.pi
c = 3e8  # Speed of light (m/s)

# Function to calculate radar range
def radar_range_eq(P_t, G_t, G_r, f, sigma, S_min, L):
    # Calculate wavelength (lambda)
    wavelength = c / f
    # Radar range equation (in meters)
    R_max = ((P_t * G_t * G_r * wavelength**2 * sigma) / ((4 * pi)**3 * S_min * L))**(1/4)
    return R_max

# Function to simulate radar for various configurations
def simulate_radar_range(P_t, G_t, G_r, f, sigma, S_min, L_values):
    ranges = []
    for L in L_values:
        R_max = radar_range_eq(P_t, G_t, G_r, f, sigma, S_min, L)
        ranges.append(R_max)
    return ranges

# Radar parameters (example values)
P_t = 50e3  # Transmitted power in watts (50 kW)
G_t = 35  # Transmitter gain (dimensionless)
G_r = 30  # Receiver gain (dimensionless)
f = 5e9   # Radar frequency in Hz (5 GHz)
sigma = 1.0  # Radar cross section in m^2 (1 m^2)
S_min = 1e-10  # Minimum detectable signal (1e-10 W)
L_values = np.linspace(1, 5, 50)  # System losses (range from 1 to 5)

# Simulate radar range for different system losses
radar_ranges = simulate_radar_range(P_t, G_t, G_r, f, sigma, S_min, L_values)

# Plot the results
plt.figure(figsize=(8, 6))
plt.plot(L_values, radar_ranges, label='Radar Range')
plt.title('Radar Range vs System Losses')
plt.xlabel('System Loss (L)')
plt.ylabel('Maximum Detectable Range (m)')
plt.grid(True)
plt.legend()
plt.show()
