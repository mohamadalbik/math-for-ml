''' this file is about the Forbenius Norm '''
import numpy as np
import torch as pt
x = np.array([[2, 3], [4, 5]])
print(np.linalg.norm(x))
x_pt = pt.tensor([[2, 3.], [4, 5.]])
#print(pt.linalg.matrix_norm(x_pt))

#End_of_file
