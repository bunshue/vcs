# plotly 集合 3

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

print("------------------------------------------------------------")  # 60個

import plotly

print("------------------------------------------------------------")  # 60個


"""
import plotly.offline
import plotly.express as px
import plotly.graph_objects as go
import plotly.subplots

"""
print("------------------------------------------------------------")  # 60個
"""
from plotly.graph_objs import Scatter, Layout

x = [1, 2, 3, 4]
y = [4, 3, 2, 1]
plotly.offline.plot({
    "data": [Scatter(x=x, y=y)],
    "layout": Layout(title="hello world")
})


print('------------------------------------------------------------')	#60個


from plotly.graph_objs import Scatter

plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95])]
plotly.offline.plot({
    "data": data
}) 


print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(
    x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95], 
    text = ['1號', '2號', '3號', '4號'],
    textposition="top center",
    #mode='markers')]
    #mode='lines')]
    mode='markers+lines+text')]
plotly.offline.plot({
    "data": data,
    "layout": Layout(title='二年甲班成績單')
}) 

print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95], name='國文'), #第1個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[82,56,91,73], name='數學'), #第2個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[92,80,93,85], name='英文')  #第3個圖形
]
plotly.offline.plot({
    "data": data,
    "layout": Layout(title='二年甲班成績單')
}) 

print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter

#plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95])]
plotly.offline.plot({
    "data": data
})

print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter

plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95])]
plotly.offline.iplot({
    "data": data
}) 

print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(
    x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95], 
    text = ['1號', '2號', '3號', '4號'],
    textposition="top center",
    #mode='markers')]
    #mode='lines')]
    mode='markers+lines+text')]
plotly.offline.iplot({
    "data": data,
    "layout": Layout(title='二年甲班成績單')
}) 

print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67,89,72,95], name='國文'), #第1個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[82,56,91,73], name='數學'), #第2個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[92,80,93,85], name='英文')  #第3個圖形
]
plotly.offline.iplot({
    "data": data,
    "layout": Layout(title='二年甲班成績單')
}) 

"""
print("------------------------------------------------------------")  # 60個

from plotly.graph_objs import Scatter

plotly.offline.init_notebook_mode(connected=True)

data = [Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67, 89, 72, 95])]
plotly.offline.iplot({"data": data})


from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [
    Scatter(
        x=["林大明", "陳聰明", "黃美麗", "熊小娟"],
        y=[67, 89, 72, 95],
        text=["1號", "2號", "3號", "4號"],
        textposition="top center",
        # mode='markers')]
        # mode='lines')]
        mode="markers+lines+text",
    )
]
plotly.offline.iplot({"data": data, "layout": Layout(title="二年甲班成績單")})


from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

data = [
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[67, 89, 72, 95], name="國文"),  # 第1個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[82, 56, 91, 73], name="數學"),  # 第2個圖形
    Scatter(x=["林大明", "陳聰明", "黃美麗", "熊小娟"], y=[92, 80, 93, 85], name="英文"),  # 第3個圖形
]
plotly.offline.iplot({"data": data, "layout": Layout(title="二年甲班成績單")})

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("作業完成")
print("------------------------------------------------------------")  # 60個
sys.exit()

print("------------------------------------------------------------")  # 60個
