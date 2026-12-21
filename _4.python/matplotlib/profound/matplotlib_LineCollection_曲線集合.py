"""
使用matplotlib.collections顯示大量曲線

LineCollection_直線集合
PolyCollection_多邊形集合
EllipseCollection_橢圓形集合
"""

print("------------------------------------------------------------")  # 60個

# 共同
import os
import sys
import time
import math
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

font_filename = "D:/_git/vcs/_1.data/______test_files1/_font/msch.ttf"
# 設定中文字型及負號正確顯示
# 設定中文字型檔
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"  # 將字體換成 Microsoft JhengHei
# 設定負號
plt.rcParams["axes.unicode_minus"] = False  # 讓負號可正常顯示
plt.rcParams["font.size"] = 12  # 設定字型大小


def show():
    plt.tight_layout()
    plt.show()


print("------------------------------------------------------------")  # 60個

# 使用各種圖形集合
from matplotlib import collections as mc

print("------------------------------------------------------------")  # 60個
# LineCollection
print("------------------------------------------------------------")  # 60個

# 定義 5 條線
lines = [
    [(1, 1), (3, 3)],  # 第一條：斜線
    [(1, 3), (3, 1)],  # 第二條：反斜線
    [(4, 1), (4, 3)],  # 第三條：垂直線
    [(5, 2), (7, 2)],  # 第四條：水平線
    [(8, 1), (9, 3), (10, 1)],  # 第五條：折線
]
# LineCollection 不會自動把最後一個點接回第一個點。

# 建立 LineCollection
line_collection = mc.LineCollection(
    lines,
    # colors="r",
    colors=["red", "green", "blue", "cyan", "magenta"],
    # linewidths=5,
    linewidths=[1, 3, 5, 7, 9],
    alpha=0.8,
)

fig, ax = plt.subplots()

# 將線段加入繪圖區域
# 加入直線線段(Line)
ax.add_collection(line_collection)

# 設定座標範圍
ax.set_xlim(0, 11)
ax.set_ylim(0, 4)

ax.set_aspect("equal")  # 設定 X、Y 軸比例相同

ax.set_title("LineCollection 範例")

plt.show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

lines = [
    [[100, 0], [195, 70], [158, 180], [42, 180], [5, 70], [100, 0]],
    [[300, 0], [395, 70], [358, 180], [242, 180], [205, 70], [300, 0]],
    [[200, 200], [295, 270], [258, 380], [142, 380], [105, 270], [200, 200]],
]

# print(lines)


fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4))  # 1X2 子圖

print("------------------------------")  # 30個

line_collection = mc.LineCollection(lines, colors="r", linewidths=1, alpha=0.8)

# 將線段加入繪圖區域
# 加入直線線段(Line)
ax1.add_collection(line_collection)  # add_collection 只能用 ax

ax1.set_aspect("equal")  # 設定 X、Y 軸比例相同

ax1.autoscale()
# ax1.axis("off")

print("曲線數 :", len(line_collection.get_paths()))
print("曲線顏色數 :", len(line_collection.get_edgecolors()))

print("------------------------------")  # 30個

polys = mc.PolyCollection(lines, color="r", facecolors="none")
# 加入多邊形(Poly)
ax2.add_collection(polys)
ax2.set_aspect("equal")  # 設定 X、Y 軸比例相同
ax2.autoscale()

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


"""
matplotlib.collections.PolyCollection
可以用來一次繪製多個多邊形，
並設定它們的顏色、邊框及透明度。
"""

# 定義三個多邊形
lines = [
    [(1, 1), (3, 1), (2, 3)],  # 三角形
    [(4, 1), (6, 1), (6, 3), (4, 3)],  # 四邊形
    [(7, 1), (9, 1), (10, 2), (9, 3), (7, 3)],  # 五邊形
]

# 每個多邊形對應的數值
levels = [10, 50, 90]
# 這三個數值分別對應三個多邊形

# 建立 PolyCollection, PolyCollection 預設會自動封閉多邊形
polys = mc.PolyCollection(
    lines,
    array=np.array(levels),
    # facecolors="none",  # 表示不填充多邊形內部
    cmap="viridis",
    edgecolors="black",
    linewidths=2,
)

# fig, ax = plt.subplots()
fig, ax = plt.subplots(figsize=(8, 8))

# 加入多邊形(Poly)
ax.add_collection(polys)

# 設定顯示範圍
ax.set_xlim(0, 11)
ax.set_ylim(0, 4)
ax.set_title("PolyCollection 範例")

ax.set_aspect("equal")  # 設定 X、Y 軸比例相同

plt.colorbar(polys, ax=ax)  # 顯示顏色對照表

plt.show()

"""
# 執行後會看到三個多邊形，分別根據 levels 的數值顯示不同顏色。
當指定：
array=np.array(levels)
再搭配：
cmap="viridis"
Matplotlib 就會依照數值與 colormap 決定各多邊形的填充顏色。
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
Matplotlib 多邊形繪製

對於繪圖而言，多邊形繪製是個常見需求，
想在 Matplotlib 繪製多邊形，
可以透過 matplotlib.collections 的 PolyCollection 收集多邊形頂點
"""

ax = plt.gca()

# 加入多邊形(Poly)
ax.add_collection(
    mc.PolyCollection(
        [
            [[0, 0], [10, 0], [0, 10]],  # 三角形
            [[0, 20], [20, 20], [20, 40], [0, 40]],  # 長方形
        ]
    )
)

# 加入多邊形(Poly)
ax.add_collection(
    mc.PolyCollection(
        [[[25, 15], [45, 20], [45, 40], [40, 45], [30, 40]]],  # 五邊形
        linewidth=0.1,
        facecolor="red",
        edgecolor="black",
    )
)

ax.set_xlim([0, 50])
ax.set_ylim([0, 50])
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
Matplotlib 多邊形繪製
來運用多邊形繪製來產生〈NumPy 陣列資料型態〉中的謝爾賓斯基三角形：
"""


def sierpinski(n):
    def quotientAndRemainderZero(elem, n):
        quotient = elem // n
        remainder = elem % n
        return quotient & remainder == 0

    quotientAndRemainderZero = np.frompyfunc(quotientAndRemainderZero, 2, 1)

    nums = np.arange(n**2)
    nums = nums[np.where(quotientAndRemainderZero(nums, n))]
    return (nums % n, nums // n)


# 在每個 x, y 建立一個三角形
def tri(x, y):
    return [[x, y], [x + 1, y], [x, y + 1]]


tri = np.frompyfunc(tri, 2, 1)

n = 32
x, y = sierpinski(n)

ax = plt.gca()
# 加入多邊形(Poly)
ax.add_collection(mc.PolyCollection(tri(x, y)))
ax.set_xlim([0, n])
ax.set_ylim([0, n])

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def star_polygon(x, y, r, theta, n, s):
    angles = np.arange(0, 2 * np.pi, 2 * np.pi / 2 / n) + theta
    xs = r * np.cos(angles)
    ys = r * np.sin(angles)
    xs[1::2] *= s
    ys[1::2] *= s
    xs += x
    ys += y
    return np.vstack([xs, ys]).T


stars = []
for i in range(200):
    star = star_polygon(
        np.random.randint(800),
        np.random.randint(500),
        np.random.uniform(5, 20),
        np.random.uniform(0, 2 * np.pi),
        np.random.randint(3, 9),
        np.random.uniform(0.1, 0.7),
    )
    stars.append(star)

fig, ax = plt.subplots(figsize=(10, 5))

polygons = mc.PolyCollection(stars, alpha=0.5, array=np.random.rand(len(stars)))
# 加入多邊形(Poly)
ax.add_collection(polygons)  # add_collection 只能用 ax
ax.autoscale()
ax.margins(0)
ax.set_aspect("equal")  # 設定 X、Y 軸比例相同

show()

print("length of facecolors:", len(polygons.get_facecolors()))
print("length of edgecolors:", len(polygons.get_edgecolors()))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 橢圓集合(EllipseCollection)

# `EllipseColletion`的`unit`參數：`unit='x'`（左圖）、`unit='xy'`（右圖）
angles = np.linspace(0, 2 * np.pi, 12, endpoint=False)
offsets = np.c_[3 * np.cos(angles), 2 * np.sin(angles)]
angles_deg = np.rad2deg(angles)
widths = np.full_like(angles, 2)
heights = np.full_like(angles, 1)

fig, axes = plt.subplots(1, 2, figsize=(12, 4))  # 1X2 子圖

ellipse_collection0 = mc.EllipseCollection(
    widths,
    heights,
    angles_deg,
    units="x",
    array=angles,
    offsets=offsets,
    transOffset=axes[0].transData,
)

# 加入多邊形(Poly)
axes[0].add_collection(ellipse_collection0)  # add_collection 只能用 ax
axes[0].axis((-5, 5, -5, 5))

ellipse_collection1 = mc.EllipseCollection(
    widths,
    heights,
    angles_deg,
    units="xy",
    array=angles,
    offsets=offsets,
    transOffset=axes[1].transData,
)

# 加入多邊形(Poly)
axes[1].add_collection(ellipse_collection1)  # add_collection 只能用 ax
axes[1].axis((-5, 5, -5, 5))
# axes[1].set_aspect("equal")  # 設定 X、Y 軸比例相同
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
Matplotlib 多邊形繪製

若要在三維空間繪製多邊形，
可以透過 mpl_toolkits.mplot3d.art3d 的 Poly3DCollection，
例如在〈Matplotlib 三角曲面〉透過六次呼叫 plot_surface 來繪製立方體的範例
"""

from mpl_toolkits.mplot3d.art3d import Poly3DCollection

width = 30
depth = 40
height = 50


def box(width, depth, height):
    faces = Poly3DCollection(
        [
            [[0, 0, 0], [width, 0, 0], [width, depth, 0], [0, depth, 0]],
            [
                [0, 0, height],
                [width, 0, height],
                [width, depth, height],
                [0, depth, height],
            ],
            [[0, 0, 0], [width, 0, 0], [width, 0, height], [0, 0, height]],
            [
                [0, depth, 0],
                [width, depth, 0],
                [width, depth, height],
                [0, depth, height],
            ],
            [[0, 0, 0], [0, depth, 0], [0, depth, height], [0, 0, height]],
            [
                [width, 0, 0],
                [width, depth, 0],
                [width, depth, height],
                [width, 0, height],
            ],
        ]
    )
    faces.set_edgecolor("black")

    ax = plt.axes(projection="3d")
    ax.add_collection3d(faces)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")

    lim = max(width, depth, height)
    ax.set_xlim([0, lim])
    ax.set_ylim([0, lim])
    ax.set_zlim([0, lim])

    show()


box(width, depth, height)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
"""
Matplotlib 多邊形繪製
既然如此，要用 Poly3DCollection 來繪製正四面體也是可以的：
"""

from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def tetrahedron(width):
    n = width / (2**0.5) * 0.5

    xs = np.array([n, -n, n, -n])
    ys = np.array([n, n, -n, -n])
    zs = np.array([n, -n, -n, n])

    coord = np.dstack((xs, ys, zs))[0]

    faces = Poly3DCollection(
        [coord[[0, 1, 2]], coord[[1, 2, 3]], coord[[2, 3, 0]], coord[[3, 0, 1]]]
    )
    faces.set_edgecolor("black")

    ax = plt.axes(projection="3d")
    ax.add_collection3d(faces)

    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")

    ax.set_xlim([-n, n])
    ax.set_ylim([-n, n])
    ax.set_zlim([-n, n])

    show()


width = 30
tetrahedron(width)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("作業完成")
print("------------------------------------------------------------")  # 60個
sys.exit()

# 6060
print("------------------------------------------------------------")  # 60個
# 3030
print("------------------------------")  # 30個
# 1515
print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個
