import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# 绘制曲面
x = np.linspace(-5, 5, 100)
y = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x, y)
Z = X**2 + Y**2

ax.plot_surface(X, Y, Z, alpha=0.6)

# 获取坐标范围
xmin, xmax = -5, 5
ymin, ymax = -5, 5
zmin, zmax = 0, 50

# 绘制 X、Y、Z 三条坐标轴
ax.plot([xmin, xmax], [0, 0], [0, 0], linewidth=3)
ax.plot([0, 0], [ymin, ymax], [0, 0], linewidth=3)
ax.plot([0, 0], [0, 0], [zmin, zmax], linewidth=3)

# 添加 X、Y、Z 标签
ax.text(xmax, 0, 0, 'X', fontsize=16)
ax.text(0, ymax, 0, 'Y', fontsize=16)
ax.text(0, 0, zmax, 'Z', fontsize=16)

ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('z')

plt.show()