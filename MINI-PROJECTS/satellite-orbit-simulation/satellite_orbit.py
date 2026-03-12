import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# orbit radius
r = 1

# angles
theta = np.linspace(0, 2*np.pi, 200)

# create plot
fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-1.5,1.5)
ax.set_ylim(-1.5,1.5)

# earth
earth = plt.Circle((0,0),0.2,color='blue')
ax.add_patch(earth)

# orbit path
ax.plot(r*np.cos(theta), r*np.sin(theta), linestyle="--")

# satellite
satellite, = ax.plot([],[],'ro')

def update(frame):
    x = r*np.cos(frame)
    y = r*np.sin(frame)
    satellite.set_data(x,y)
    return satellite,

ani = FuncAnimation(fig, update, frames=theta, interval=50)

plt.title("Satellite Orbit Simulation")
plt.show()