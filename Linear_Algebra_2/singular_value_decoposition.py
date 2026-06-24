''' this file is fot studying SVD (singular value decomposition) '''
import torch as pt
import numpy as np
A = np.array([[-1, 2],
[3, -2],
[5, 7]])

AA_t_lambdas, AA_t_v = np.linalg.eig(np.dot(A, A.T))
A_tA_lambdas, A_tA_v = np.linalg.eig(np.dot(A.T, A))
sv = np.diag(np.sqrt(A_tA_lambdas))
sv_daig = np.concatenate([sv, [[0, 0]]], axis = 0)
#print(sv_daig == (np.eye(len(A[:,0]), len(A[0, :])))*np.sqrt(A_tA_lambdas))
#print(np.dot(AA_t_v, np.dot(sv_daig, A_tA_v.T)))
D = np.array([[25, 2, -5], [3, -2, 1], [5, 7, 4.]])
D_t = D.T
sl, sv, sr = np.linalg.svd(D)
I = np.eye(len(D[:,0]), len(D[0, :]))
sv_diag = I * sv
Dsl = np.linalg.eig(np.matmul(D, D_t)).eigenvectors
DtD = np.matmul(D.T, D)
dtd_lambda ,Dsr = np.linalg.eig(DtD)
Dsr_T = Dsr.T
Dsv = np.sqrt(np.linalg.eig(np.matmul(D, D_t)).eigenvalues)
DI = np.eye(len(D[:,0]), len(D[0, :]))
DSv_diag = DI * Dsv
print(f'left singular vectors :\n {sl}\n {Dsl}\n singular values diagnol matrix :\
\n{sv_diag}\n {DSv_diag}\n right singular vectors :\n {sr}\n {Dsr_T}')
#print(np.matmul(sl, np.matmul(sv_diag, sr)))
p_pt = pt.tensor([[25, 2, -5], [3, -2, 1], [5, 7, 4.]])

pp_t = pt.matmul(p_pt, p_pt.T)
p_tp = pt.matmul(p_pt.T, p_pt)
sl = pt.linalg.eig(pp_t).eigenvectors #pylint: disable = E
sr = pt.linalg.eig(p_tp).eigenvectors #pylint: disable = E
sr_T = sr.T
sv = pt.sqrt(pt.linalg.eig((p_tp)).eigenvalues) #pylint: disable = E
I = pt.eye(len(p_pt[:, 0]), len(p_pt[0, :]))
sv_daig = I * sv
#print(sl==Dsl, sv_daig == DSv_daig, sr_T==Dsr_T)
#print(pt.matmul(sl, pt.matmul(sv_daig, sr_T)))
