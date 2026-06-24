''' This file is for studying 2-dimensional tensors(matrices)
special matrices Symmetric and identity 
'''
import numpy as np
x = np.array([[25, 2], [5, 26], [3, 7]])
# x.shape
# x.size
# x[:, 1]
# x[0, :]
# x[0:2, 0:2]

symm = np.array([[0, 1, 2], [1, 7, 8], [2, 8, 9]]) #Symmetric
print(symm == symm.T)#In symmetric matrices X.T == x

iden = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]) #Identity
vec = np.array([1, 3, 5, 6])
print(np.dot(iden, vec))#multiplying a vector by an Identity array gives us the vector

# End_of_file
