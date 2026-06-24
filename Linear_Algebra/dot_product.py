''' this file is for studying Dot product for vectors and matrices '''
import numpy as np

#For vectors is summing element-wise product for all elements of both

a = np.array([25, 14, 6])
b = a + 6

print(np.dot(a, b))

#For matrices its a little bit diffrent
x = np.array([[25, 2], [15, 4], [52, 4]])

y = x.T
print(x.shape)
print(y.shape)

#print(np.dot(x, y)) #the number of columns in the first matrix must be equal to the number of rows in the second matrix

#End_of_file
