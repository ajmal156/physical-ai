import numpy as np
import matplotlib.pyplot as plt

R = np.array([
    [0, -1],
    [1,  0]
])

position = np.array([3, 2])

transformed_position = R @ position


print("Original position:", position)
print("Transformed position:", transformed_position)



plt.scatter(position[0], position[1], label="Original position")
plt.scatter(transformed_position[0], transformed_position[1], label="Transformed position")
 
# Draw lines from origin to both positions
plt.plot([0, position[0]], [0, position[1]], "--")
plt.plot([0, transformed_position[0]],[0, transformed_position[1]], "--")

# TODO 5: Add labels, title, grid and legend
plt.xlabel("X position")
plt.ylabel("Y position")
plt.title("2D Robot Position Rotation")
plt.grid(True)
plt.legend()
plt.axis("equal")

plt.show()