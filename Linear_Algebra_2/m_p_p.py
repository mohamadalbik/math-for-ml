'''this file is for studying the Moore-Penrose pseudoinverse
                A+ = V D+ UT '''
import numpy as np
import torch as pt
A = np.array([[-1, 2], [3, -2], [5, 7]])

U, d, VT = np.linalg.svd(A)
Dinv = np.linalg.inv(np.diag(d))
Dplus = np.concatenate([Dinv, np.array([[0, 0]]).T], axis = 1)
print(np.dot(VT.T, np.dot(Dplus, U.T)))
B = pt.tensor([[-1, 2], [3, -2], [5, 7.]])
#pylint:disable=E
U, s, VT = pt.linalg.svd(B)
Sinv = pt.linalg.inv(pt.diag(s))
Splus = pt.concatenate([Sinv, pt.tensor([[0, 0]]).T], axis = 1)
print(pt.matmul(VT.T, pt.matmul(Splus, U.T)))
