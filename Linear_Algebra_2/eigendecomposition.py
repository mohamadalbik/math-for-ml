''' this file is for studying Eigendecomposition '''
import numpy as np
import torch as pt
import matplotlib.pyplot as plt
from plot import plot_vectors
from plot import vectorfy
A = np.array([[4, 2], [-5, -3]])
lambdas, V = np.linalg.eig(A)
#print(V)
Lmabdas = np.diag(lambdas)
#print(Lmabdas)
inv_V = np.linalg.inv(V)
#print(inv_V)
#print(np.dot(np.dot(V, Lmabdas), inv_V))
# for a real symmetrical matrix
S = np.array([[2., 1],[1, 2]])
lambdas, Q = np.linalg.eig(S)
#print(Q)
Lmabdas = np.diag(lambdas)
#print(Lmabdas)
#print(Q.T)
#print(np.dot(np.dot(Q, Lmabdas), Q.T))
# everything above but using pytorch
A_pt = pt.tensor([[25, 2, -5.], [3, -2, 1.], [5, 7, 4.]])
eigens = pt.linalg.eig(A_pt) #pylint: disable = E1102:not-callable
#print(eigens)
v_pt = eigens.eigenvectors
#print(v_pt)
v_pt_inv = pt.inverse(v_pt)
#print(v_pt_inv)
Lmabdas_pt = pt.diag(eigens.eigenvalues)
#print(Lmabdas_pt)
#print(pt.matmul(v_pt, pt.matmul(Lmabdas_pt, v_pt_inv)))

S_pt = pt.tensor([[25, 2, -5.], [2, -2, 1.], [-5, 1, 4.]])
eigens = pt.linalg.eig(S_pt) #pylint: disable = E1102:not-callable
#print(eigens)
v_pt = eigens.eigenvectors
#print(v_pt)
Lmabdas_pt = pt.diag(eigens.eigenvalues)
#print(Lmabdas_pt)
#print(pt.matmul(v_pt, pt.matmul(Lmabdas_pt, v_pt.T)))
E = np.array([[1,0], [3, 1]])
lambdas, v = np.linalg.eig(E)
Ev = np.dot(E, v)
print(np.round(lambdas), np.round(v))

plot_vectors([vectorfy(E, 0), vectorfy(E, 1), vectorfy(Ev, 0), vectorfy(Ev, 1)],\
    ['blue', 'green', 'lightblue', 'lightgreen'])
plt.xlim(-3, 4)
plt.ylim(-3, 4)
plt.show()

#End_of_line
