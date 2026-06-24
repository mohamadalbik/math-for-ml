''' this file is for studying the trace opertator
                Sigma(A[i][i]) '''
import numpy as np
import torch as pt
A = np.array([[26, 2], [5, 4]])
A_trace = np.trace(A)
#the trace opertor hasa number of useful proerties that may come in handy:
#like rearranging linear algabric equations, e.g:
#Tr(A) = TR(A.T)
#Assuming the matrix shapes line up : TR(ABC) = TR(BCA )= TR(CAB)
#In particular, the race operator can provide a convenient way to caculate the
#the forbenius norm: ||A||F = (Tr(A A.T))**1/2
A_pt = pt.tensor([[-1., 2], [3, -2], [5, 7]])
A_pt_trace = pt.trace(A_pt)
#||A||F = (Tr(A A.T))**1/2
A_pt_fnorm = pt.linalg.norm(A_pt) #pylint: disable =E
A_pt_norm_trace = pt.sqrt(pt.trace(pt.matmul(A_pt, A_pt.T)))
print(bool(A_pt_fnorm == A_pt_norm_trace))
