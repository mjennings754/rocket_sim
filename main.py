import numpy as np
import matplotlib.pyplot as plt

g = 9.81

mass_empty = 1000
fuel_mass = 500
burn_rate = 5
thrust = 20000

dt = 0.1
time = 0
max_time = 200

velocity = 0
height = 0
mass = mass_empty + fuel_mass

times = []
heights = []
velocities = []

while time < max_time and height >= 0:
    if fuel_mass > 0:
        current_thrust = thrust
        fuel_used = min(burn_rate * dt, fuel_mass)
        fuel_mass -= fuel_used
        mass -= fuel_used
    else:
        current_thrust = 0

    force = current_thrust - mass * g
    acceleration = force / mass

    velocity += acceleration * dt
    height += velocity * dt

    times.append(time)
    heights.append(height)
    velocities.append(velocity)

    time += dt

plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.plot(times, heights)
plt.xlabel("Times (s)")
plt.ylabel("Height (m)")
plt.title("Rocket height")

plt.subplot(1,2,2)
plt.plot(times, velocities)
plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title("Rocket Velocity")

plt.tight_layout()
plt.show()
