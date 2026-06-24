''' this file is a PCA project using the iris classic dataset'''
from sklearn import datasets
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
#pylint: disable = E
iris = datasets.load_iris()
iris_data = iris.data
# _, ax1 = plt.subplots()
# scatter = ax1.scatter(iris.data[:, 0], iris.data[:, 1], c=iris.target)
# ax1.set(xlabel=iris.feature_names[0], ylabel=iris.feature_names[1])
# _ = ax1.legend(
#     scatter.legend_elements()[0], iris.target_names, loc="lower right", title="Classes"
# )

iris_data = StandardScaler().fit_transform(iris_data)

data_reduced = PCA(n_components= 3).fit_transform(iris_data)

fig = plt.figure(1, figsize=(8, 6))
ax = fig.add_subplot(111, projection="3d", elev=-150, azim=110)
ax.scatter(
    data_reduced[:, 0],
    data_reduced[:, 1],
    data_reduced[:, 2],
    c = iris.target,
    s = 40
)

ax.set_title("First three PCA dimensions")
ax.set_xlabel("1st Eigenvector")
ax.set_xticklabels([])
ax.set_ylabel("2nd Eigenvector")
ax.set_yticklabels([])
ax.set_zlabel("3rd Eigenvector")
ax.set_zticklabels([])
plt.show()
