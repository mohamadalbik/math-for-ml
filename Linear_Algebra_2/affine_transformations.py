''' this file is about studying affine transformation '''
import string
import numpy as np
import matplotlib.pyplot as plt
from plot import plot_vectors

v = np.array([3, 1])
i = np.array([[-1, 0], [0, -1,]])
vi  = np.dot(v, i)
plot_vectors([v, vi], ['lightblue', 'blue' ])
plt.xlim(-5, 5)
plt.ylim(-5, 5)
plt.show()


# this code is the Affine transformation for 4 points this transformation
# include rotation by 45° clockwise and scaling by 2


# points a, b and, c
a, b, c, d = (0, 1, 0), (1, 0, 1), (0, -1, 2), (-1, 0, 3)

# matrix with row vectors of points
A = np.array([a, b, c, d])

# 3x3 Identity transformation matrix
I = np.eye(3)

COLOR_LUT = 'rgbc'
xs = []
ys = []
fig = plt.figure()
ax = plt.gca()
for row in A:
    output_row = I @ row
    x, y, i = output_row
    xs.append(x)
    ys.append(y)
    i = int(i) # convert float to int for indexing
    c = COLOR_LUT[i]
    plt.scatter(x, y, color=c)
    plt.text(x + 0.15, y, f"{string.ascii_letters[i]}")
xs.append(xs[0])
ys.append(ys[0])
plt.plot(xs, ys, color="gray", linestyle='dotted')
ax.set_xticks(np.arange(-2.5, 3, 0.5))
ax.set_yticks(np.arange(-2.5, 3, 0.5))
PIE = np.pi
cos45 = np.cos(-PIE/4)
sin45 = np.sin(-PIE/4)
T_s = np.array([[2*cos45, -2*sin45, 0], [2*sin45,\
     2*cos45, 0], [0, 0, 1]])

fig = plt.figure()
ax = plt.gca()
xs_s = []
ys_s = []
for row in A:
    output_row = T_s @ row
    x, y, i = row
    x_s, y_s, i_s = output_row
    xs_s.append(x_s)
    ys_s.append(y_s)
    i, i_s = int(i), int(i_s) # convert float to int for indexing
    c, c_s = COLOR_LUT[i], COLOR_LUT[i_s] # these are the same but, it's good to be explicit
    plt.scatter(x, y, color=c)
    plt.scatter(x_s, y_s, color=c_s)
    plt.text(x + 0.15, y, f"{string.ascii_letters[int(i)]}")
    plt.text(x_s + 0.15, y_s, f"{string .ascii_letters[int(i_s)]}'")

xs_s.append(xs_s[0])
ys_s.append(ys_s[0])
plt.plot(xs, ys, color="gray", linestyle='dotted')
plt.plot(xs_s, ys_s, color="gray", linestyle='dotted')
ax.set_xticks(np.arange(-2.5, 3, 0.5))
ax.set_yticks(np.arange(-2.5, 3, 0.5))
plt.grid()

#End_of_file
