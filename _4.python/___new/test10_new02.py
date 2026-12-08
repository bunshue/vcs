"""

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
import seaborn as sns  # 海生, 自動把圖畫得比較好看

font_filename = "D:/_git/vcs/_1.data/______test_files1/_font/msch.ttf"
# 設定中文字型及負號正確顯示
# 設定中文字型檔
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"  # 將字體換成 Microsoft JhengHei
# 設定負號
plt.rcParams["axes.unicode_minus"] = False  # 讓負號可正常顯示
plt.rcParams["font.size"] = 12  # 設定字型大小

print("------------------------------------------------------------")  # 60個
print(time.ctime())
print("------------------------------------------------------------")  # 60個

def show():
    # return
    # plt.tight_layout()
    plt.show()


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
import tkinter as tk
window = tk.Tk()
window.title("Hello World!")
# window.minsize(width=500, height=500) #  設定最小視窗大小, 視窗可拉大, 不可縮小
# window.resizable(width=False, height=False)  # 設定不能調整大小
window.mainloop()
"""

"""
import tkinter as tk
window = tk.Tk()
window.title('window')
window.geometry('500x100') #寬度*高度, 設定視窗大小
label_1 = tk.Label(window, text='Hello World', bg='yellow', fg='#bd34eb', font=('Arial', 12))
#label_1.grid(column=0, row=0)
label_1.pack() # 預設位置’top’來配置標籤
window.mainloop()

"""

"""
# 取得 Entry 的資料

import tkinter

def add_num():
    result.set(num1.get() + num2.get())
    
win = tkinter.Tk()
win.title('加法視窗程式')
num1=tkinter.DoubleVar()
num2=tkinter.DoubleVar()
result=tkinter.DoubleVar()

item1=tkinter.Entry(win, width=10, textvariable=num1)
label1=tkinter.Label(win, width=5, text='+')
item2=tkinter.Entry(win, width=10, textvariable=num2)
btn=tkinter.Button(win, width=5, text='=', command=add_num)
label2=tkinter.Label(win, width=10, textvariable=result)
item1.pack(side='left')
label1.pack(side='left')
item2.pack(side='left')
btn.pack(side='left')
label2.pack(side='left')
win.mainloop()
"""


import tkinter as tk

win = tk.Tk()
win.geometry("200x100")
radioValue = tk.IntVar()
rdioOne = tk.Radiobutton(win, text="January", variable=radioValue, value=0)
rdioTwo = tk.Radiobutton(win, text="Febuary", variable=radioValue, value=1)
rdioThree = tk.Radiobutton(win, text="March", variable=radioValue, value=2)
rdioOne.grid(column=0, row=0, sticky="W")
rdioTwo.grid(column=0, row=1, sticky="W")
rdioThree.grid(column=0, row=2, sticky="W")
labelValue = tk.Label(win, textvariable=radioValue)
labelValue.grid(column=2, row=0, sticky="E", padx=40)
win.mainloop()


# 建立資料的寫法

cc = np.arange(-5, 5, 0.1)

MIN = -5
MAX = 5
N = 21
print("從", MIN, "到", MAX, "平均分成", N, "點")
cc = np.linspace(MIN, MAX, N)
print("共", len(cc), "點")
print(cc)

print("------------------------------------------------------------")  # 60個

"""
cc = np.mgrid[0 : 2.0 * np.pi : 20j]
print('共', len(cc), '點')
print(cc)
"""
MIN = -5
MAX = 5
N = 21
print("從", MIN, "到", MAX, "平均分成", N, "點")

cc = np.mgrid[0 : 2.0 * np.pi : 21j]  # 要多一個j => 複數
print("共", len(cc), "點")
print(cc)


cc = np.mgrid[0:10:11j]
print("共", len(cc), "點")
print(cc)

print("------------------------------------------------------------")  # 60個

print("np.mgrid : mesh-grid")
print("mesh結構")
cc = np.mgrid[0:5, 0:5]
print(cc)
print(cc.shape)

MIN = -5
MAX = 5
N = 21
print("從", MIN, "到", MAX, "平均分成", N, "點")
cc = np.mgrid[MIN:MAX:21j]
print(cc)
print(cc.shape)

cc = np.mgrid[0:4]
print(cc)
print(cc.shape)

print("mesh結構")
cc = np.mgrid[0:4, 0:5, 0:6]
# print(cc)
print(cc.shape)

# (3, 4, 5, 6)


print("------------------------------------------------------------")  # 60個

z = np.linspace(0, 1, 300)
r = np.linspace(0, 1.2, 40)
x = np.linspace(0, 10, 100)
y = np.sin(x)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 取得 CPU 個數 3個方法

import psutil

"""有psutil，使用psutil.cpu_count计算cpu个数"""
g_cpu_cnt = psutil.cpu_count(logical=True) * 1
print("g_cpu_cnt =", g_cpu_cnt)

g_cpu_cnt = os.cpu_count()
print("g_cpu_cnt =", g_cpu_cnt)

import multiprocessing as mp

g_cpu_cnt = mp.cpu_count()
print("g_cpu_cnt =", g_cpu_cnt)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import re
import platform
import warnings
from enum import Enum
from os import path


# ＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊ 数据目录 start ＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊
"""
    abu 文件目录根目录
    windows应该使用磁盘空间比较充足的盘符，比如：d://, e:/, f:///

    eg:
    root_drive = 'd://'
    root_drive = 'e://'
    root_drive = 'f://'
"""
print("ddddddddd")

root_drive = path.expanduser("~")

print("root_drive =", root_drive)

print("__file__ :", __file__)

new_path = os.path.abspath(
    os.path.join(os.path.dirname(os.path.realpath(str(__file__))), os.path.pardir)
)
# 改变路径
root_drive = new_path
print("root_drive is change to {}".format(root_drive))

"""abu数据缓存主目录文件夹"""
g_project_root = path.join(root_drive, "abu")

"""abu数据文件夹 ~/abu/data"""
g_project_data_dir = path.join(g_project_root, "data")

"""abu日志文件夹 ~/abu/log"""
g_project_log_dir = path.join(g_project_root, "log")

"""abu数据库文件夹 ~/abu/db"""
g_project_db_dir = path.join(g_project_root, "db")

"""abu缓存文件夹 ~/abu/cache"""
g_project_cache_dir = path.join(g_project_data_dir, "cache")

"""abu项目数据主文件目录，即项目中的RomDataBu位置"""
g_project_rom_data_dir = path.join(
    path.dirname(path.abspath(path.realpath(__file__))), "../RomDataBu"
)

"""abu日志文件 ~/abu/log/info.log"""
g_project_log_info = path.join(g_project_log_dir, "info.log")

"""hdf5做为金融时间序列存储的路径"""
g_project_kl_df_data = path.join(g_project_data_dir, "df_kl.h5")

_p_dir = os.path.abspath(
    os.path.join(os.path.dirname(os.path.realpath(__file__)), os.path.pardir)
)

# 不再使用hdf5做为默认，有windows用户的hdf5环境有问题
"""使用书中相同的沙盒数据环境，RomDataBu/csv内置的金融时间序列文件"""
g_project_kl_df_data_example = os.path.join(_p_dir, "RomDataBu/tmp_csv")
print(g_project_kl_df_data_example)

#  ＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊ 日志 end ＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊＊

g_plt_figsize = (14, 7)


def init_plot_set():
    # 全局plot设置
    import seaborn as sns

    sns.set_context("notebook", rc={"figure.figsize": g_plt_figsize})
    sns.set_style("darkgrid")


init_plot_set()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import tempfile
from gtts import gTTS
from pygame import mixer

mixer.init()  # 初始化 mixer 物件

text = "找不到相關的維基百科資料"
lang = "zh-tw"


with tempfile.NamedTemporaryFile() as ntf:
    tts = gTTS(text=text, lang=lang)
    tts.save(f"{ntf.name}.mp3")
    mixer.music.load(f"{ntf.name}.mp3")
    mixer.music.play()
    while mixer.music.get_busy():
        pass

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

aa = 120 * 1.78 + 210 * 2.55 + 170 * 3.80 + 200 * 5.14 + 300 * 6.44
aa = aa + 75
print("一次1000度 : ", aa)
print(aa / 1000)

aa = 100 * 1.78
aa = aa + 75
print("一次100度 : ", aa)
print(aa / 100)


# 假設每戶用電300度
aa = 120 * 1.78 + 180 * 2.55 + 75
print(aa)
print(aa * 2)
print(aa * 2 / 600)

# 假設一戶用電600度
aa = 120 * 1.78 + 210 * 2.55 + 170 * 3.80 + 100 * 5.14 + 75
print(aa)
print(aa / 600)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import ctypes
import requests


def show_message(title, text):
    # Windows 彈出訊息框
    ctypes.windll.user32.MessageBoxW(0, text, title, 1)


def check_internet():
    try:
        # 嘗試連線 Google
        requests.get("https://www.google.com", timeout=3)
        return True
    except requests.RequestException:
        return False


def main():
    last_status = None
    while True:
        status = check_internet()
        if status and last_status == False:
            print("✅ 網路已恢復連線")
            show_message("網路狀態", "✅ 網路已恢復連線")
        elif not status and last_status == True:
            print("⚠️ 網路斷線")
            show_message("網路狀態", "⚠️ 網路斷線")
        elif last_status is None:
            # 第一次檢查
            print("目前網路狀態:", "連線中" if status else "已斷線")
        last_status = status
        time.sleep(5)  # 每 5 秒檢查一次


if __name__ == "__main__":
    main()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from opencc import OpenCC

print('簡中轉正中')
cc = OpenCC('s2t')

text = "正体中文转换成简体中文范例"
print("簡中 :", text)

text = cc.convert(text)
print("正中 :", text)

print("---------------")  # 15個

print('正中轉簡中')
cc = OpenCC('t2s')

text = "正體中文轉換成簡體中文範例"
print("正中 :", text)

text = cc.convert(text)
print("簡中 :", text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 用 str.isalpha() 篩選文字

text = "大家好，我今年30歲! Hello 123"

result = ""

for ch in text:
    if ch.isalpha():
        result += ch

print(result)

# 直接指定要刪除的符號
text = "大家好，我是David。"

punctuation = "，。！？；：、"
punctuation = "，。！？；：、（）【】《》〈〉「」『』,.!?;:()[]{}\"'"

for p in punctuation:
    text = text.replace(p, "")

print(text)


# 只保留中文
text = """
大家好！
I am David.
今天股票上漲123點。
"""

result = ""

for ch in text:
    if '\u4e00' <= ch <= '\u9fff':
        result += ch

print(result)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def get_text():
    # filename = "D:/_git/vcs/_ok_program/小朋友讀唐詩/data/article.txt"
    filename = "D:/_git/vcs/_ok_program/小朋友讀唐詩/data/poetry.txt"
    with open(filename, "r", encoding="big5") as f:
        text = f.read()
        return text
    
print("------------------------------")  # 30個

text = "我愛台灣"

for i in range(len(text) - 1):
    word = text[i] + text[i + 1]
    print(word)


print("------------------------------")  # 30個

print('統計單字出現頻率')

from collections import Counter
import jieba
import re

text ="""
PotPlayer

視頻/視頻渲染器/ [選] 內置Direct3D 11 視頻渲染器

聲音/規格化-混響/[取消勾選] 播放時開啟規格化

右鍵 / 播放 / [勾選] 鼠標指向進度條時顯示縮略圖

播放 / [勾選] 記憶播放位置

右鍵 / 字幕 / 在線字幕搜索 / 在線字幕搜索設置
"""

# print(text)

text = get_text()
# print(text)

print("------------------------------")  # 30個

print("字頻統計, 使用 re")

# 去除標點符號, 只保留中文字
text = re.sub(r"[^\u4e00-\u9fff]", "", text)
text = re.sub(r"[^\u4e00-\u9fff]", " ", text)
# print(text)

counter = Counter(text)

# 前10名
for char, count in counter.most_common(10):
    print(f"[{char}] {count} 次")

print("------------------------------")  # 30個

print("字頻統計, 不使用 re")
chars = []

for ch in text:
    if '\u4e00' <= ch <= '\u9fff':
        chars.append(ch)

# print(chars)

# 前10名
counter = Counter(chars)

for ch, count in counter.most_common(10):
    print(f"[{ch}] {count} 次")

print("------------------------------")  # 30個

print("詞頻統計")
words = jieba.cut(text)

counter = Counter(words)

# 前10名
for word, count in counter.most_common(10):
    print(f"[{word}] {count} 次")

    
print("------------------------------------------------------------")  # 60個

text = "我要吃飯我要睡覺"
text = get_text()
# print(text)

data = {}  # 建立一個字典儲存字頻的結果

def is_chinese(ch):
    return '\u4e00' <= ch <= '\u9fff'

for ch in text:
    # 清除空白與標點符號 same
    # if ch in " ，。！？；：「」『』（）()":
    #    continue
    if not is_chinese(ch):
        continue

    if ch not in data:
        data[ch] = 0

    data[ch] += 1

# print(type(data))
# print(data)

# 排序
result = sorted(
    data.items(),
    key=lambda x: x[1],
    reverse=True
)

# print(result)

for ch, count in result[:10]:
    print(ch, count)


print("------------------------------")  # 30個

data = {}  # 建立一個字典儲存 雙字頻 的結果

# 去除標點符號, 只保留中文字
text = re.sub(r"[^\u4e00-\u9fff]", "", text)
text = re.sub(r"[^\u4e00-\u9fff]", " ", text)
# print(text)


for i in range(len(text) - 1):

    word = text[i] + text[i + 1]

    if word not in data:
        data[word] = 0

    data[word] += 1

# print(data)

# 排序
result = sorted(
    data.items(),
    key=lambda x: x[1],
    reverse=True
)

# print(result)

for ch, count in result[:10]:
    print(ch, count)


"""
# 三字(Trigram)

for i in range(len(text) - 2):
    word = text[i] + text[i+1] + text[i+2]
"""

# word = text[i:i+3]   # 三字
# word = text[i:i+4]   # 四字
# word = text[i:i+5]   # 五字

print("------------------------------------------------------------")  # 60個

# 加上去除空白與標點

data = {}  # 建立一個字典儲存字頻的結果

text = """
離婚後我成了首富！
重生後，我嫁給了首富。
戰神歸來。
"""
""" 使用 all()
for i in range(len(text) - 1):

    word = text[i:i+2]

    # 只保留兩個都是中文字的組合
    if not all('\u4e00' <= ch <= '\u9fff' for ch in word):
        continue

    if word not in data:
        data[word] = 0

    data[word] += 1
"""

def is_chinese(ch):
    return '\u4e00' <= ch <= '\u9fff'

data = {}  # 建立一個字典儲存字頻的結果

for i in range(len(text)-1):

    ch1 = text[i]
    ch2 = text[i+1]

    if not is_chinese(ch1):
        continue

    if not is_chinese(ch2):
        continue

    word = ch1 + ch2

    if word not in data:
        data[word] = 0

    data[word] += 1
    
# 依照次數排序
result = sorted(
    data.items(),
    key=lambda x: x[1],
    reverse=True
)

for word, count in result:
    print(word, count)

print("------------------------------")  # 30個

text = get_text()
# print(text)

def is_chinese(ch):
    return '\u4e00' <= ch <= '\u9fff'

data = {}  # 建立一個字典儲存字頻的結果

for i in range(len(text) - 1):

    word = text[i:i + 2]

    ok = True

    for ch in word:
        if not is_chinese(ch):
            ok = False
            break

    if not ok:
        continue

    if word not in data:
        data[word] = 0

    data[word] += 1


result = sorted(
    data.items(),
    key=lambda x: x[1],
    reverse=True
)

for word, count in result[:10]:
    print(f"[{word}] {count} 次")


""" 若是三字頻
for i in range(len(text) - 2):
    word = text[i:i + 3]
"""

print("------------------------------")  # 30個

# N 字頻

def is_chinese(ch):
    return '\u4e00' <= ch <= '\u9fff'


def count_ngram(text, n):

    data = {}

    for i in range(len(text) - n + 1):

        word = text[i:i+n]

        ok = True

        for ch in word:
            if not is_chinese(ch):
                ok = False
                break

        if not ok:
            continue

        if word not in data:
            data[word] = 0

        data[word] += 1

    return data


text = get_text()

# 二字頻率
result2 = count_ngram(text, 2)

# 三字頻率
result3 = count_ngram(text, 3)

print("===== 二字頻率 =====")

for word, count in sorted(
        result2.items(),
        key=lambda x: x[1],
        reverse=True)[:10]:

    print(word, count)

print()

print("===== 三字頻率 =====")

for word, count in sorted(
        result3.items(),
        key=lambda x: x[1],
        reverse=True)[:10]:

    print(word, count)

print("------------------------------------------------------------")  # 60個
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
