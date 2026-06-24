''' this file is for a function that plots vectors '''
import numpy as np
import matplotlib.pyplot as plt


def plot_vectors(vectors, color):
    ''' this function is for plotting vectors in arrows-like shape '''
    plt.figure()
    plt.axvline(x = 0, color = 'lightgrey')
    plt.axhline(y = 0, color = 'lightgrey')
    for _, item in enumerate(vectors):
        xvec = np.concatenate([[0, 0], item])
        plt.quiver([xvec[0]], xvec[[1]],xvec[[2]],xvec[[3]],\
            angles= 'xy', scale_units = 'xy', scale = 1, color = color[_])

def vectorfy(tensor, index):
    ''' return a specific row of a matrix as vector 
    used as the plot_vectors agruments '''
    return tensor[index, :]
#End_of_file
