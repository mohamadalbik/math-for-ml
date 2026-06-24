''' this file is for studying vectors (1 dimensional tensors) and there transpositions ! 
    , and also Norms (L2 norm)
    and also some special vectors (basis, orthogonal, orthonomal)
'''

import numpy as np


# lets try with them with numpy fisrt

x = np.array([25, 2, 5]) # this is a vector in one dimensional space
                           #so we cant transpose is at all
# print(len(x))
# print(x.shape)
# print(type(x))
# print(type(x[0]))

# lets make it into two dimensional space to transpose it

y = np.array([[25, 2, 5]])
# we can see the extra straight brackets this made the vector into two dimensional space
#print(y.shape)
y_t = y.T # we needed to assign it to a new vector
          #because it an attr and it doesnt flip the orginal vector
#print(y_t)
#print(y_t.shape)
z = np.array([np.zeros(3)])
#print(z.T)
x_norm = np.linalg.norm(x)
#print(x_norm)
unit_vector = np.array([1, 1])
unit_vector_norm = round(np.linalg.norm(unit_vector)) # its 1.4 without rounding
#print(unit_vector_norm)
# Squared L2 norm (||x||₂)²
#print(np.dot(y, y_t ))
# The Max Norm
#print(np.max(np.abs(x)))
# Basis vectors
i = np.array([[1, 0]]) # still one dimensional on the euclidean plane but on the x axes
j = np.array([[0, 1]]) # still one dimensional on the euclidean plane but on the y axes
# print(i.shape)
# print(j.shape)

# print(np.linalg.norm(i), np.linalg.norm(j))
# print(np.dot(i, j.T))

# End_of_file
