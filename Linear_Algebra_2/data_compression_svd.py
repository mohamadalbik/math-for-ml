''' this file is for studying data compression using the SVD  '''
from PIL import Image
import matplotlib.pyplot as plt
import numpy as np
img = Image.open('assets/Tame_Impala_Currents.png')
#plt.imshow(img)
imggrey = img.convert('LA')
#plt.imshow(imggrey)
#plt.show()
imgmat = np.array(list(imggrey.getdata(band= 0)), dtype= float)
#because the rows are on the Y axis and the columns are on the x axis
imgmat.shape = (imggrey.size[1], imggrey.size[0])
imgmat = np.matrix(imgmat)
#plt.imshow(imgmat, cmap = 'grey')
U, sigma, V = np.linalg.svd(imgmat)
#print(U)
#reconstimg = np.matrix(U[:, :1] * np.diag(sigma[:1])* np.matrix(V[:1, :]))
#plt.imshow(reconstimg, cmap= 'grey')

fig, axes = plt.subplots(3, 3, figsize=(12, 12))
axes = axes.flatten()
for ax, i in zip(axes, [1, 2, 4, 8, 16, 32, 64, 128, 256]):
    reconstimg = np.matrix(U[:, :i] * np.diag(sigma[:i]) * np.matrix(V[:i, :]))
    ax.imshow(reconstimg, cmap='gray')
    ax.set_title(f'Components: {i}')
    ax.axis('off')

plt.tight_layout()
plt.show()
