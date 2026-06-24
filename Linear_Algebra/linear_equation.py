''' this module is for trying numpy and matplotlib and coding a linear
 equation and the first tensor with no dimections a Scalar 
'''
#import torch
import numpy as np
import matplotlib.pyplot as plt

# t = np.linspace(0, 70, 1000)
# x_pt = torch.tensor(25, dtype= int)
# d_r = 1 * t
# d_s = 4 * (t - 30)
# fig, ax = plt.subplots()
# plt.title('A bank robber get cought')
# plt.xlabel('time (min)')
# plt.ylabel('distance (km)')
# ax.set_xlim([0, 40])
# ax.set_ylim([0, 100])
# ax.plot(t, d_r, c = 'blue')
# ax.plot(t, d_s, c = 'red')
# plt.axvline(x=40, color='purple', linestyle='--')
# _ = plt.axhline(y=40, color='purple', linestyle='--')

# print(x_pt)
# print(x_pt)

# x = np.linspace(-10, 10, 1000)

# y1 = x * 3
# y2 = 1 + ((5 * x) / 2)

# fig, ay = plt.subplots()
# plt.xlabel('x')
# plt.ylabel('y')
# ay.set_xlim([0, 3])
# ay.set_ylim([0, 8])
# ay.plot(x, y1, color = 'green')
# ay.plot(x, y2, color = 'blue')
# plt.axvline(x = 2, color = 'purple', linestyle = '--')
# _ = plt.axhline(y = 6, color = 'purple', linestyle = '--')

# y1 = -5 + ( 2 * x ) / 3
# y2 = (7 - 2 * x ) / 5

# fig, az = plt.subplots()
# plt.axvline(x = 0, color = 'lightgrey')
# plt.axhline(y = 0, color = 'lightgrey')
# az.set_xlim([-2, 10])
# az.set_ylim([-6, 4])
# az.plot(x, y1, color = 'green')
# az.plot(x, y2, color = 'blue')
# plt.axvline(x = 6, color = 'purple', linestyle = '--')
# _ = plt.axhline(y = -1, color = 'purple', linestyle = '--')


#Create a 4th rank tensor with random values
tensor_4d = np.random.rand(3, 3, 3, 3)

#Visualize slices of the 4th rank tensor
fig, axes = plt.subplots(3, 3, figsize=(10, 10))
for i in range(3):
    for j in range(3):
        axes[i, j].imshow(tensor_4d[i, j, :, :], cmap='viridis')
        axes[i, j].set_title(f'Slice {i},{j}')
        axes[i, j].axis('off')

plt.tight_layout()
plt.show()

# End-of-file (EOF)
