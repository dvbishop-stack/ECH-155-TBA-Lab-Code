# TBA Kinetics Analysis
# ECH-155 Lab - TBA Conversion to Isobutene and Water
# Reaction: (CH3)3COH -> (CH3)2C=CH2 + H2O

# =============================================================================
# Import Libraries
# =============================================================================
import numpy as np
import matplotlib.pyplot as plt

# =============================================================================
# Enter Your Raw Data Here
# =============================================================================

# Example: time in minutes, conversion as a fraction (0 to 1)
time = []        # e.g. [0, 5, 10, 15, 20, 25, 30]
conversion = []  # e.g. [0.0, 0.10, 0.18, 0.25, 0.31, 0.36, 0.40]

# =============================================================================
# Plot Conversion vs. Time
# =============================================================================

plt.figure()
plt.plot(time, conversion, 'o-', label='TBA Conversion')
plt.xlabel('Time (min)')
plt.ylabel('Conversion X')
plt.title('TBA to Isobutene: Conversion vs. Time')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
