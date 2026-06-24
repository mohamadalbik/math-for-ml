''' this file is studying matrix inversion and its use and its limitations '''

import numpy as np
#import matplotlib.pyplot as plt

# x = np.array([[4, 2], [-5, -3]])
# x_inv = np.linalg.inv(x)
# y = np.array([[4], [7]])
# w = np.dot(x_inv, y)
# print(w)
# print(np.dot(x, w))

#can't be inverted if its a singular matrix e.g.
singualr_matrix = np.array([[4, 1], [8, 2]])#second line is the first*2/singular
#print(np.linalg.inv(singualr_matrix))#Singular matrix error
#can't be inverted if its overdetermined i.e nrows>ncol
#underdetermined e.g nrows<ncol

# Create a 3x3 matrix
matrix = np.array([[2/3, 1/3, 2/3],
                   [-2/3, 2/3, 1/3],
                   [1/3, 2/3, -2/3]])
# print("Original Matrix:\n", matrix)

# # Calculate the inverse of the matrix
# inverse_matrix = np.linalg.inv(matrix)
# print("Inverse Matrix:\n", inverse_matrix)

# # Plot the original matrix
# plt.subplot(1, 2, 1)
# plt.imshow(matrix, cmap='viridis', interpolation='none')
# plt.title('Original Matrix')
# plt.colorbar()

# # Plot the inverse matrix
# plt.subplot(1, 2, 2)
# plt.imshow(inverse_matrix, cmap='viridis', interpolation='none')
# plt.title('Inverse Matrix')
# plt.colorbar()

# plt.tight_layout()
# plt.show()
vec1 = matrix[:, 1]
vec2 = matrix[:, 2]
print(np.dot(vec1.T, vec2))

#End_of_file
