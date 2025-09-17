import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np
from matplotlib.animation import FuncAnimation

# Parameters
grid_size = 4
spacing = 1.0
frames = 120

# Generate 4D vertices
vertices_4d = []
for w in range(grid_size):
	for x in range(grid_size):
		for y in range(grid_size):
			for z in range(grid_size):
				vertices_4d.append(np.array([w, x, y, z]))

vertices_4d = np.array(vertices_4d)
center = (grid_size - 1) / 2

# Generate edges (connect vertices differing by exactly 1 coordinate)
edges = []
for i, v1 in enumerate(vertices_4d):
	for j, v2 in enumerate(vertices_4d):
		if i < j and np.sum(v1 != v2) == 1:
			edges.append((i, j))

edges = np.array(edges)

# 4D rotation around W-X plane
def rotate_4d(v, angle):
	w, x, y, z = v
	cos_a = np.cos(angle)
	sin_a = np.sin(angle)
	w1 = w * cos_a - x * sin_a
	x1 = w * sin_a + x * cos_a
	return np.array([w1, x1, y, z])

# 4D to 3D projection (perspective along W)
def project_4d_to_3d(v):
	w, x, y, z = v
	factor = 1 / (grid_size + 0.5 - w)
	return np.array([(x - center) * factor * spacing,
					 (y - center) * factor * spacing,
					 (z - center) * factor * spacing])

# Set up Matplotlib 3D plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.set_xlim(-2, 2)
ax.set_ylim(-2, 2)
ax.set_zlim(-2, 2)

lines = [ax.plot([], [], [], color='b')[0] for _ in edges]

def update(frame):
	angle = frame / frames * 2 * np.pi
	rotated = np.array([rotate_4d(v, angle) for v in vertices_4d])
	projected = np.array([project_4d_to_3d(v) for v in rotated])
	
	for line, (i, j) in zip(lines, edges):
		xs = [projected[i,0], projected[j,0]]
		ys = [projected[i,1], projected[j,1]]
		zs = [projected[i,2], projected[j,2]]
		line.set_data(xs, ys)
		line.set_3d_properties(zs)
	return lines

ani = FuncAnimation(fig, update, frames=frames, interval=50, blit=False)
plt.show()
