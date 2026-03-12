import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

theta = np.linspace(0, 2*np.pi, 200)

earth_r = 1
mars_r = 1.5
venus_r = 0.7

fig, ax = plt.subplots()
ax.set_aspect('equal')
ax.set_xlim(-2,2)
ax.set_ylim(-2,2)

sun = plt.Circle((0,0),0.1,color='yellow')
ax.add_patch(sun)

earth, = ax.plot([],[],'bo',label="Earth")
mars, = ax.plot([],[],'ro',label="Mars")
venus, = ax.plot([],[],'go',label="Venus")

ax.plot(earth_r*np.cos(theta),earth_r*np.sin(theta))
ax.plot(mars_r*np.cos(theta),mars_r*np.sin(theta))
ax.plot(venus_r*np.cos(theta),venus_r*np.sin(theta))

def update(frame):
    earth.set_data(earth_r*np.cos(frame), earth_r*np.sin(frame))
    mars.set_data(mars_r*np.cos(frame*0.8), mars_r*np.sin(frame*0.8))
    venus.set_data(venus_r*np.cos(frame*1.3), venus_r*np.sin(frame*1.3))
    return earth,mars,venus

ani = FuncAnimation(fig, update, frames=theta, interval=50)

plt.title("Solar System Visualization")
plt.legend()
plt.show()