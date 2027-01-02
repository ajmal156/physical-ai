import numpy as np
import matplotlib.pyplot as plt 


point = np.array([3, 0]) # vector initial point

theta = np.radians(90) 

# Rotation matrix 
Rotation_matrix = np.array([
    [np.cos(theta) , -np.sin(theta)],
    [np.sin(theta) , np.cos(theta)]
])

# rotation or transform vector 
rotation = Rotation_matrix @ point

magnitude = np.linalg.norm(Rotation_matrix)



print("Original Rotation matrix:\n", Rotation_matrix)
print("Magnitude rotation matrix: ", magnitude)
print("Rotation vector: ", rotation)

plt.figure(figsize=(6 ,6))

plt.quiver(0, 0, point[0], point[1], color="green", angles="xy", scale_units="xy", scale=1, label="Original point")
plt.scatter(point[0], point[1], marker="o")
plt.quiver(0, 0, rotation[0], rotation[1], color="red", angles="xy", scale_units="xy", scale=1, label="Rotation points")
plt.scatter(rotation[0], rotation[1] , marker="o")

plt.xlim(-6, 6)
plt.ylim(-6, 6)
plt.xlabel("X axes")
plt.ylabel("Y axes")
plt.title("2D Rotation point for 90 Degress")
plt.grid(True)
plt.legend()
# plt.axes("equal")
plt.show()

