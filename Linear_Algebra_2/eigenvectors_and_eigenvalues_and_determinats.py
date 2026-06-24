''' this folder is for studying Eigenvectors and eigenvalues and the Determinats '''
import numpy as np
from plot import plot_vectors
from plot import vectorfy
import matplotlib.pyplot as plt

A = np.array([[-1, 4], [2, -2]])
lambdas, V = np.linalg.eig(A)
#print(V, lambdas)
#v is the martix containing the eigenvectors of a matrix as many as it has of columns
#lamdbas is a vector of eigenvalues, scalars as many as the matrix has in columns
# λv = Av
v = V[:, 0]
lambdah = lambdas[0]
Av = np.dot(A, v)
v2 = V[:, 1]
lambdaV = lambdas[1] * v2
#plot_vectors([Av, v, lambdaV, v2], ['blue', 'lightblue', 'green', 'lightgreen'])
plt.xlim(-4, 4)
plt.ylim(-4, 4)
#plt.show()

X = np.array([[25, 2, 9.], [5, 26, -5], [3, 7, -1]])
lambdas, v = np.linalg.eig(X) # pylint: disable=E1102:not-callable
v1 = v[:, 0]
x_v1 = np.dot(X, v1)
lambdas_x1 = lambdas[0] * v1
#print(lambdas_x1, x_v1)
#The det of a matrix X == the product of all it's eigenvalues.
#print(np.round(np.linalg.det(X)) == np.round((np.prod(lambdas))))
#the |det()| of a matrix is what impact this matrix will do to another matrix's
#volume when its applyed to it (so a matrix of det 4 will result a 4 times bigger area)

#if |det(x)| = 0 this collapses the volume into one deminsion(eigenvlaue = 0)
B = np.array([[1,0], [0,1]])
A = np.array([[2, 1], [-8, -4]])
#print(np.abs(np.linalg.det(A)))
bA = np.dot(A, B)
#plot_vectors([vectorfy(B, 0), vectorfy(B, 1), vectorfy(bA, 0), vectorfy(bA, 1)]\
#    , ['blue', 'lightblue','green', 'lightgreen'])
plt.xlim(-10, 10)
plt.ylim(-10, 10)
#plt.show()
#if |det(x)| = 1 this will preserv the volume(eigenvlaues = 1)
I = np.eye(2)
#print(np.abs(np.linalg.det(I)))
bI = np.dot(I, B)
#plot_vectors([vectorfy(B, 0), vectorfy(B, 1), vectorfy(bI, 0), vectorfy(bI, 1)]\
#    , ['blue', 'lightblue','green', 'lightgreen'])
plt.xlim(-1, 2)
plt.ylim(-1, 2)
#plt.show()
#if 0 < |det(x)| < 1 this will contracts the volume(so if 0.5 volume will be half)
B2 = B * 2
Z = np.array([[-0.5, 0],[0, 1]])
#print(np.abs(np.linalg.det(Z)))
b2Z = np.dot(Z, B2)
#plot_vectors([vectorfy(B2, 0), vectorfy(B2, 1), vectorfy(b2Z, 0), vectorfy(b2Z, 1)]\
#    , ['blue', 'lightblue','green', 'lightgreen'])
plt.xlim(-1, 2)
plt.ylim(-1, 2)
#plt.show()
#if |det(x)| > 1 then the matrix which the matrix of det>1 will expand in volume
Y = np.array([[-2, 0],[0, -2]])
print(np.abs(np.linalg.det(Y)))
b2Y = np.dot(Y, B2)
plot_vectors([vectorfy(B2, 0), vectorfy(B2, 1), vectorfy(b2Y, 0), vectorfy(b2Y, 1)]\
    , ['blue', 'lightblue','green', 'lightgreen'])
plt.xlim(-6, 6)
plt.ylim(-6, 6)
plt.show()

#End_of_file
