import numpy as np
import matplotlib.pyplot as plt

# Define constants
pi = np.pi
c = 3e8  # Speed of light in m/s

# Function to calculate radar range
def radar_range_eq(P_t, G_t, G_r, f, sigma, S_min, L):
    # Calculate wavelength (lambda)
    wavelength = c / f
    # Radar range equation
    R_max = ((P_t * G_t * G_r * wavelength**2 * sigma) / ((4 * pi)**3 * S_min * L))**(1/4)
    return R_max

# Simulate radar range for various system losses
def simulate_radar_range(P_t, G_t, G_r, f, sigma, S_min, L_values):
    ranges = []
    for L in L_values:
        R_max = radar_range_eq(P_t, G_t, G_r, f, sigma, S_min, L)
        ranges.append(R_max)
    return ranges

# Radar parameters
P_t = 50e3  # Transmitted power in watts (50 kW)
G_t = 35  # Transmitter gain (dimensionless)
G_r = 30  # Receiver gain (dimensionless)
f = 5e9   # Radar frequency in Hz (5 GHz)
sigma = 1.0  # Radar cross section in m^2
S_min = 1e-10  # Minimum detectable signal in W
L_values = np.linspace(1, 5, 50)  # System losses

# Simulate radar range
radar_ranges = simulate_radar_range(P_t, G_t, G_r, f, sigma, S_min, L_values)

# Plot results
plt.figure(figsize=(10, 7))

# Plot 1: Radar Range vs System Loss
plt.subplot(2, 1, 1)
plt.plot(L_values, radar_ranges, color='b', label='Radar Range', linewidth=2)
plt.title('Radar Range vs System Losses', fontsize=16, fontweight='bold')
plt.xlabel('System Loss (L)', fontsize=12)
plt.ylabel('Maximum Detectable Range (m)', fontsize=12)
plt.grid(True)
plt.legend()

# Plot 2: Annotated version of radar range
plt.subplot(2, 1, 2)
plt.plot(L_values, radar_ranges, 'g--', linewidth=2)
plt.title('Detailed Analysis of Radar Range', fontsize=16, fontweight='bold')
plt.xlabel('System Loss (L)', fontsize=12)
plt.ylabel('Maximum Detectable Range (m)', fontsize=12)

# Highlighting specific points for presentation
plt.scatter(L_values[10], radar_ranges[10], color='r', zorder=5)  # Example point 1
plt.text(L_values[10], radar_ranges[10], f'Range = {radar_ranges[10]:.2f} m\nat L = {L_values[10]:.2f}', 
         fontsize=10, color='black', ha='right')

plt.scatter(L_values[30], radar_ranges[30], color='purple', zorder=5)  # Example point 2
plt.text(L_values[30], radar_ranges[30], f'Range = {radar_ranges[30]:.2f} m\nat L = {L_values[30]:.2f}', 
         fontsize=10, color='black', ha='left')

# Add grid and customize presentation
plt.grid(True)

# Show plots
plt.tight_layout()
plt.show()
