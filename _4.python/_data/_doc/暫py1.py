


# ------------------------------------------------------------  # 60個

os.makedirs("./matplotlib_year", exist_ok=True)

os.makedirs('./2022',exist_ok=True)



# ------------------------------------------------------------  # 60個



s = "That I ever did see. Dusty as the handle on the door"

index = s.find("Dusty")
print(index)

# ------------------------------------------------------------  # 60個

import os

a = "../maxine/侖新科技/精密儀器室"
files = os.listdir(a)
g = len(a)
print(g)

for i in range(0, g):
    os.rename(f"../maxine/侖新科技/精密儀器室/{files[i]}", f"../maxine/侖新科技/有機/{i}.jpg")

# 將路徑存到ａ　變數當中，透過os.listdir 將a 當中所有檔案存到files，利用變數讀取a 裡面有多少檔案，也可以使用讀取files讀出檔案數量
# 更換檔案名，從0開始到g ，一個一個檔案批次更改，更改後的檔案放在另外一個檔案家中，檔案名稱隨著i 變動

# ------------------------------------------------------------  # 60個

import time

print(time.localtime())
# print(time.sleep()) 寫法錯誤，讓程式停止指定秒數，在各種領域都會用到。像在爬蟲中就會為了避免太頻繁對伺服器發送要求而讓每一次的發送請求都加入time.sleep()，避免被伺服器偵測。單位是秒。
print(time.time())

a = time.localtime()
print("今天是", a.tm_mon, "/", a.tm_mday)

# time.gmtime() 回傳世界utc時間 並非本地時間
# time.asctime() time.locaaltime()取出的時間轉成字串(list)的形式
print(time.asctime())


# time.strftime() 根據需求指定形式顯示
print(time.strftime("%Y / %m / %d %H:%M:%S", a))

# ------------------------------------------------------------  # 60個

# 字串格式化:想要在字串內回傳變數的值，要用f 字串。 用法是在字串前加入f ，並在回傳直前加大括弧{}
a = 10
print(f"I　have {a} bananas")

# ------------------------------------------------------------  # 60個

import random

# Generate a random integer between 1 and 10
random_number = random.randint(1, 10)
print(random_number)
# 不能用random的檔案名!!

import random

print(random.randrange(1, 11, 3))  # random choose from 1,4,7,10

# random.choice 從指定串列中抽出元素
import random

print(random.choice(["good morning", "good evening", "good night"]))

# 字串形式，會獨立字元(character)抽選
import random

print(random.choice("abcdefg"))


# random.choices 指定特定串列中抽出複數元素
# 常用參數K:指定取出的數量& weights: 指定取出的機率
import random

a = ["good morning", "good evening", "good night"]
print(random.choices(a, k=2))

# ｒａｎｄｏｍ．ｓａｍｐｌｅ　:從指定的字串(string)中取出特定數量的值，並以串列(list)形式回傳

import random

print(random.sample("abcdefg", 3))

# random.shuffle() 打亂元素順序
import random

x = ["a", "b", "c"]
random.shuffle(x)
print(x)

# ------------------------------------------------------------  # 60個

import os

path = os.getcwd()  # 得到當前路徑
print(path)

# os.rename:更改檔案名
# os.rename('test/a.txt','test/abc.txt')
# os.remove :刪除檔案
os.remove("test/b.txt")

# os.rmdir:刪除檔案夾(需要是空目錄)
os.rmdir("test")

# ------------------------------------------------------------  # 60個

# python中非常重要的檔案管理套件，叫做os。它可以用來幫助你管理資料夾中的檔案，當然也可以做到一次更動檔名或資料的功能，

import os

# 創建一個資料夾，利用os.mkdir這個指令，mkdir是MakeDictionaries的意思，顧名思義就是創建一個資料夾。


# os.mkdir('./test')


# after commanding 可以使用os.rmdir(RemoveDictionaries)來刪除指定資料夾。
# 檔案管理套件，當然可以取得檔案的資料，就先從取得檔名開始講起，取得路徑下檔名非常的簡單，只要使用os.listdir就好了，例如我在剛剛的test資料夾中放了兩個檔案，a.txt跟b.txt，然後使用os.listdir:


list = os.listdir("./test")
print(list)
# 以串列(list) 形式顯示


# two way to open files
##　os.open  There are three parameters that can be placed in open, which are the file path, the reading and writing method, and the encoding method.

f = open("./test/a.txt", "r", encoding="utf-8")
print(f.read())

f = open("./test/a.txt", "w", encoding="utf-8")
f.write("這是測試 w 的功能，更改檔案")
f.close()  # 檔案打開後，要close掉
x = open("./test/a.txt", "r", encoding="utf-8")
print(x.read())

f = open("./test/b.txt", "a", encoding="utf-8")
f.write("測試a 的功能，在文件後方輸入資料")
f.close()
y = open("./test/b.txt", "r", encoding="utf-8")
print(y.read())

# ------------------------------------------------------------  # 60個

from collections import Counter

# 模擬從網頁抓下來、清理掉全形空白後的考生名單
raw_names = ["陳怡君", "林雅婷", "張志豪", "李怡君", "王冠宇", "黃雅婷", "周怡君"]

# 去除第一個字（簡易取名字，若要更精準可先排除複姓如歐陽、司馬）
given_names = [name[1:] for name in raw_names if len(name) >= 2]

# 統計最常出現的前 3 個名字
top_names = Counter(given_names).most_common(3)
print(top_names)
# 輸出: [('怡君', 3), ('雅婷', 2), ('志豪', 1)]

# ------------------------------------------------------------  # 60個

# 開啟CSV檔案寫入資料
csvfile = "tmp_CompanySales222333.csv"
with open(csvfile, "w+", newline="", encoding="utf-8") as fp:
	writer = csv.writer(fp)
	rowList = ["AAAA", "BBBB", "CCCC", "DDDD"]
	writer.writerow(rowList)
	writer.writerow(rowList)
	writer.writerow(rowList)
	writer.writerow(rowList)
	writer.writerow(rowList)
	writer.writerow(rowList)



看顯卡型號

!nvidia-smi

# ------------------------------------------------------------  # 60個

是想問 Parallel.For 跟 Parallel.ForEach 差在哪裡 嗎？



其實可以把它想成：

for (...)
對應：
Parallel.For(...)


而
foreach (...)
對應：
Parallel.ForEach(...)

Parallel.For(0, 100, i =>
{
    Console.WriteLine(i);
});


Parallel.ForEach(files, file =>
{
    Console.WriteLine(file);
});





你的檔案統計範例

你之前常常寫：

foreach (string filename in
    Directory.GetFiles(
        foldername,
        "*.*",
        SearchOption.AllDirectories))
{
    total_size +=
        new FileInfo(filename).Length;
}

如果只是讀取：

Parallel.ForEach(files, file =>
{
    long size =
        new FileInfo(file).Length;
});

沒問題。

using System.Threading;

long total_size = 0;

Parallel.ForEach(files, file =>
{
    long size =
        new FileInfo(file).Length;

    Interlocked.Add(
        ref total_size,
        size);
});



Parallel.ForEach(files,
    new ParallelOptions
    {
        MaxDegreeOfParallelism = 4
    },
    file =>
    {
        Convert(file);
    });

以前的CPU
Core i7-7700
4 Core
8 Thread
4 顆真正的核心，但每個核心可以同時執行兩條執行緒：
4 Core × 2 = 8 Thread
=> Hyper-Threading

    
我有一個 CPU 是 Intel Core 5 120U，他說是:
• 核心／執行緒：10 核 12 緒（2 個效能核心 P-core + 8 個效率核心 E-core）

2 個 P-Core (效能核心, 支援 HyperThreading) 2 P-Core = 4 Thread
8 個 E-Core (效率核心) 8 E-Core = 8 Thread
10 Core
12 Thread
Environment.ProcessorCount = 12
P-Core = 壯漢
E-Core = 普通工人


那先不說我的Core 5 120U，因為裡面還有P-Core和E-Core，

我們先講 Core i7-7700，你說這個有 4 Core 8 Thread

在我不知道 多核心平行轉換 時，我做一個很複雜的運算
那是說，整個CPU就只有1個Core用1個Thread來做事，是這樣嗎?



<br>
關於你說的 多核心平行轉換, Parallel.ForEach(...)
可否給我一個Visual C#範例，讓我見識一下這個東西的厲害?
<br>
<br>




但如果單執行緒時 CPU 還能 Turbo 到很高時脈，

例如：

單核心 5GHz
全核心 3GHz



Windows 的排程器會自由調度。

第1秒
跑在 Core #1

第2秒
跑在 Core #3

第3秒
跑在 Core #0


那我可以指定哪個Core來執行工作嗎?

例如我有4 Core, 每個Core有兩個Thread

我要
Core  #1 做 do_something_1()
Core  #2 做 do_something_2()
Core  #3 做 do_something_3()
Core  #4 做 do_something_4()

這樣可以嗎?

Processor Affinity
處理器親和性 => 這個 Thread 偏好在哪些 CPU 上執行

Core0 Thread0
Core0 Thread1

Core1 Thread0
Core1 Thread1

Core2 Thread0
Core2 Thread1

Core3 Thread0
Core3 Thread1

Windows 看到的是：
CPU 0
CPU 1
CPU 2
CPU 3
CPU 4
CPU 5
CPU 6
CPU 7
共 8 個 Logical Processor。

using System.Diagnostics;

Process.GetCurrentProcess().ProcessorAffinity = (IntPtr)1;
00000001
只用 CPU0
    
Process.GetCurrentProcess().ProcessorAffinity = (IntPtr)15;
00001111
CPU0
CPU1
CPU2
CPU3
可以使用。


如果我現在的 CPU 是 4 Core 8 Thread

我寫了
for(int i=0;i<800;i++)
{
    new Thread(Work).Start();
}


Affinity Mask 是什麼？

0001
CPU0

0010
CPU1

0100
CPU2

1000
CPU3


(IntPtr)(1 << cpuNo)
cpuNo=0 → 0001

cpuNo=1 → 0010

cpuNo=2 → 0100

cpuNo=3 → 1000


指定多個 CPU


SetThreadAffinityMask(GetCurrentThread(),(IntPtr)3);
0011
CPU0 或 CPU1


VS2010 時代更常看到的方法

其實很多人不是綁 Thread。

而是綁整個 Process：

using System.Diagnostics;
 
Process p =
    Process.GetCurrentProcess();
 
p.ProcessorAffinity =
    (IntPtr)0x0F;

代表：

00001111

只允許：

CPU0
CPU1
CPU2
CPU3

使用。



    
    
    

    DateTime start = DateTime.Now;

    Parallel.ForEach(files, file =>
    {
        string pngFile =
            Path.ChangeExtension(
                file,
                ".png");

        ConvertWebpToPng(
            file,
            pngFile);
    });

    MessageBox.Show(
        "完成\r\n耗時：" +
        (DateTime.Now - start)
            .TotalSeconds
            .ToString("0.0") +
        " 秒");
}
    
# ------------------------------------------------------------  # 60個

# 取得目前所在行號

import inspect

def get_line_number():
    # f_back 代表呼叫這個函式的那一行；若要取得當下行號則不用 .f_back
    return inspect.currentframe().f_back.f_lineno

print("目前行號:", inspect.currentframe().f_lineno)  # 直接取得這一行
print("呼叫處行號:", get_line_number())             # 取得呼叫函式的這一行




import sys

# 0 代表當前這一行，1 代表上一層呼叫者的行號
print("目前行號:", sys._getframe(0).f_lineno)


import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(filename)s:%(lineno)d - %(message)s'
)

logging.debug("這裡會自動印出檔名和行號")

# ------------------------------------------------------------  # 60個

方法二：直接組合 Yahoo 字典固定音檔網址（最快、免開瀏覽器）

大部分常見英文單字的美式發音檔都遵循固定路徑規則，你可以直接用 requests 測試下載，速度最快：
                     https://s.yimg.com/bg/dict/dreye/live/m/computer.mp3
• 美式發音路徑規則：https://s.yimg.com/bg/dict/dreye/live/m/{單字小寫}.mp3
• 英式發音路徑規則：https://yimg.com{單字小寫}.mp3


# ------------------------------------------------------------  # 60個
html

<div class="compText mr-10 d-ib">
這是一個區塊容器，用來包住發音標籤與按鈕。

<span class="fz-13 fc-2nd">美式</span>
顯示「美式」兩個字。
fz-13 設定字體大小為 13px，fc-2nd 設定次要文字顏色（通常是灰色）。

# ------------------------------------------------------------  # 60個

保留 html 語法

	<section>
		<h1 id="content">第一本書</h1>
		<p>這是<strong>朱冶蕙</strong>老師寫的第二本書</p>
		<img src="picture2.jpg" width="150"
	</section>
    
	<section>
		<h1 id="content">第二本書</h1>
		<p>這是朱冶蕙老師寫的第二本書</p>
		<img src="picture3.jpg" width="200">
	</section>
	


        <div class="content">
		<div class="item1">
			<a href="http://example.com/one" class="red" id="link1">超連結a</a>
			<a href="http://example.com/two" class="red" id="link2">超連結b</a>
		</div>
        </div>



	<p class="header">
		<h1>h1 : Perl學習手札</h1>
	</p>

	<h2 class="heading">h2 : 第一章 : 關於Perl</h2>
	<h2 class="heading" id="this">h2 : 第二章 : 純量變數</h2>
	<h2 class="heading">h2 : 第三章 : 串列與陣列</h2>
	<div class="content">
		<div class="item1">
			<a href="https://easun.org/perl/perl-toc/ch04.html" class="red" id="link1">第四章 : 基本的控制結構</a><br>
			<a href="https://easun.org/perl/perl-toc/ch05.html" class="red" id="link2">第五章 : 雜湊(Hash)</a>
		</div>
		<a href="https://easun.org/perl/perl-toc/ch06.html" class="blue" id="link3">第六章 : 副常式</a><br>
	</div>
	
	<div class="main">
		<div class="container">
			<p>陣列正是解決這個問題的方案，也就是把一堆性質接近的變數放在同一個資料結構裡，這樣可以很方便的處理跟存取。</p>
		</div>
	</div>

# ------------------------------------------------------------  # 60個

# 直接寫 Python 腳本批量修改（大型專案推薦）

from pathlib import Path

for file in Path(".").rglob("*.py"):

    text = file.read_text(
        encoding="utf-8",
        errors="ignore"
    )

    text = text.replace(
        "pd.read_html(html)",
        "pd.read_html(StringIO(html))"
    )

    file.write_text(
        text,
        encoding="utf-8"
    )
    
# ------------------------------------------------------------  # 60個

import tkinter as tk

root = tk.Tk()
root.attributes("-topmost", True)

label = tk.Label(
    root,
    text="起床啦~~~~",
    font=("Microsoft JhengHei", 24)
)
label.pack(padx=50, pady=50)

root.mainloop()

# ------------------------------------------------------------  # 60個

import sys

_ver = sys.version_info

print(hex(old_wndproc))

if os.path.exists("message.txt"):

import os
os.environ["PATH"] += os.pathsep + 'C:/Program Files (x86)/Graphviz2.38/bin/'

# ------------------------------------------------------------  # 60個

import datetime
date_string = datetime.date.today().strftime("%Y-%m-%d")
print(date_string)

# ------------------------------------------------------------  # 60個

with open("message.txt","r",encoding="utf-8") as f:
	text1.delete("1.0","end")
	text1.insert("end",f.read())

# 執行程式
import subprocess
subprocess.run(["black", str(file)])

# ------------------------------------------------------------  # 60個

統一修改

FutureWarning。

舊：
data = pd.read_html(html)

新：
from io import StringIO
data = pd.read_html(StringIO(html))
# 新版要求你明確告訴 pandas：「這是一段字串，不是網址或檔案名稱」

# ------------------------------------------------------------  # 60個

import importlib.util

print('Python 是否有安裝模組?')
print(importlib.util.find_spec("selenium"))
print(importlib.util.find_spec("systimes"))

# ------------------------------------------------------------  # 60個

import sys

for p in sys.path:
    print(p)

# ------------------------------------------------------------  # 60個

import time

print(time.get_clock_info("perf_counter"))
print(time.get_clock_info("process_time"))

# 量測時間
import time

start = time.perf_counter()

# 程式碼

end = time.perf_counter()

print(end - start)

# ------------------------------------------------------------  # 60個

# 得到 python 模組的安裝檔案
print(systimes.__file__)

import systimes

print(systimes.__file__)
print(systimes.__dict__.get("__version__"))


# ------------------------------------------------------------  # 60個

抓資料並從LINE傳送

url = "https://notify-api.line.me/api/notify"
token = "你的權杖"
headers = {"Authorization": "Bearer " + token}  # 設定 LINE Notify 權杖
data = {"message": "測試一下！"}  # 設定 LINE Notify message ( 不可少 )
image = open("./test.png", "rb")  # 以二進位方式開啟圖片
imageFile = {"imageFile": image}  # 設定圖片資訊
data = requests.post(url, headers=headers, data=data, files=imageFile)  # 發送 LINE Notify


# 定義截圖的函式
def my_screenshot():
    screenImage = pyautogui.screenshot()  # 全螢幕截圖
    screenImage.save("./test.png")

    t = time.time()  # 取得到目前為止的秒數
    t1 = time.localtime(t)  # 將秒數轉換為 struct_time 格式的時間
    now = time.strftime("%Y/%m/%d %H:%M:%S", t1)  # 輸出為特定格式的文字
    sendLineNotify(now)  # 執行發送 LINE Notify 的函式，發送的訊息為時間


# 定義發送 LINE Notify 的函式
def sendLineNotify(msg):
    url = "https://notify-api.line.me/api/notify"
    token = "你的權杖"
    headers = {"Authorization": "Bearer " + token}
    data = {"message": msg}
    image = open("./test.png", "rb")
    imageFile = {"imageFile": image}
    data = requests.post(url, headers=headers, data=data, files=imageFile)


# 使用for 迴圈，每隔五秒截圖發送一次
for i in range(5):
    my_screenshot()
    sleep(5)  # 等N秒


# ------------------------------------------------------------  # 60個

from PIL import ImageGrab
image = ImageGrab.grab().convert("L")  # 全螢幕截圖並轉成灰階
image.save('cccccccc.png')

data = image.load()
if data[260, 300] > 150:
    print('亮')
else:
    print('暗')

# ------------------------------------------------------------  # 60個

import platform
print(platform.architecture())

# ------------------------------------------------------------  # 60個

https://blog.csdn.net/weixin_42527654/article/details/168493445

# ------------------------------------------------------------  # 60個

# 第一種方法：偽裝 User-Agent

from selenium import webdriver
 
options = webdriver.ChromeOptions()
 
options.add_argument(
    "--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
)
 
driver = webdriver.Chrome(options=options)




第二種方法：移除 webdriver 特徵
所以很多人會加：

options = webdriver.ChromeOptions()
 
options.add_experimental_option(
    "excludeSwitches",
    ["enable-automation"]
)
 
options.add_experimental_option(
    "useAutomationExtension",
    False
)
 
driver = webdriver.Chrome(options=options)
 
driver.execute_script("""
Object.defineProperty(
    navigator,
    'webdriver',
    {
        get: () => undefined
    }
)
""")


第三種方法：模擬真人打字

不要：
search_box.send_keys("人工智慧")

改成：
import time
import random
 
for ch in "人工智慧":
	search_box.send_keys(ch)
	time.sleep(random.uniform(0.1, 0.4))


第四種方法：使用 Cookie
你手動登入 Google 一次。

cookies = driver.get_cookies()


下次：
driver.get("https://www.google.com")
 
for cookie in cookies:
    driver.add_cookie(cookie)
 
driver.refresh()

這樣 Google 看到：
有歷史 Cookie
有登入紀錄
通常比較不容易被認定成機器人。


第五種方法：使用自己的 Chrome Profile
這招最有效。

不要開新的 Chrome。
直接使用你平常在用的瀏覽器設定。

from selenium import webdriver
 
options = webdriver.ChromeOptions()
 
options.add_argument(
    r"--user-data-dir=C:\Users\David\AppData\Local\Google\Chrome\User Data"
)
 
options.add_argument(
    "--profile-directory=Default"
)
 
driver = webdriver.Chrome(options=options)
Google 會看到：

搜尋歷史
Cookie
登入帳號
書籤
瀏覽紀錄
比較接近真人。

不過：

執行程式前必須關閉所有 Chrome。

否則會出現：



session not created
user data directory is already in use
第六種方法：undetected-chromedriver
目前 Selenium 圈子最常用。



pip install undetected-chromedriver


import undetected_chromedriver as uc
 
driver = uc.Chrome()
 
driver.get("https://www.google.com")
它會自動：

修正 webdriver 特徵
修正瀏覽器指紋
隱藏部分 Selenium 痕跡
效果通常比原生 Selenium 好得多。

第七種方法：不要用 Selenium 搜尋 Google
如果你的目的只是：



搜尋 關鍵字
取得搜尋結果
其實最好的做法是直接使用搜尋 API，而不是模擬真人操作瀏覽器。

例如：

SerpAPI
ZenRows
DataForSEO
Google Custom Search API
因為 Google 對 Selenium 搜尋特別敏感。

以你目前這段程式而言，我認為最值得先試的是：

更新到最新版 Selenium（你最近更新 Selenium 解決過問題）
使用自己的 Chrome Profile
改成真人打字速度
如果還是不行，改用 undetected-chromedriver
這四項通常就能把被檢查機器人的機率大幅降低。

順便提醒一下，你貼的 URL：



url = "<a href="https://www.google.com" ...>"
這看起來是從網頁複製過來的 HTML，不是 Python 字串。實際程式應該要寫：



url = "https://www.google.com"
否則 driver.get(url) 會失敗。







改用 Google 官方搜尋 API

加入頻率限制與錯誤重試

如何偵測驗證頁面並安全停止


傳送訊息給 Copilot


Copilot 是 AI，可能會出錯。

# ------------------------------------------------------------  # 60個

if 1 美元 = 30 NTD
24萬顆 H100  H200   75億美元 =>　一顆  937500 NTD ~ 100萬

13萬6000顆	46億美元     =>　一顆 1014705 NTD ~ 100萬

300萬張 RTX PRO 5500  350億美元 => 一張 35萬 NTD


print("按Ctrl-C 可以中斷本程式")
try:
    while True:
    	do_something()
        time.sleep(1)
except KeyboardInterrupt:
    print("\nBye")

print("------------------------------------------------------------")  # 60個

例如鏡子放在 8 公里外：

t=160003×108t=\frac{16000}{3\times10^8}t=3×10816000​ =53 μs=53\ \mu s=53 μs

在 19 世紀根本不可能直接拿計時器量 53 微秒。


因為它最直觀，也最容易和「測量一台汽車的速度」做類比，而且它恰好暴露出一個關鍵問題：

一個 8 公里外的往返路徑，光只花 50 多微秒，那 19 世紀的人到底怎麼有能力知道這件事？

這才是整個光速測量史最精彩的地方。


是啊~~~ 我說的這個方法是高中課本寫的，當時沒有深究。
後來想起來，這個距離8公里的，今天也做不到嗎?今天雷射光可以跑8公里嗎?(在空氣中)
量測50多微秒，今天要量測都還要特殊設備呢。更何況是100年前。
有的有講到一個齒輪旋轉的，你看轉速要多少?當時真的能轉出那麼高速的東西嗎?





學校換了校長，像是老皇帝駕崩、新皇帝登基，一切沒變。還是原來的學校。
學校換了名字老師操場，例如XX工學院改成YY幼兒園，


★★★☆☆


發送光脈衝。








# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個



記錄案例：

現象：
	driver = webdriver.Chrome()
發生：
	The chromedriver version cannot be discovered
原因：
	本機 Selenium 版本過舊。
解法：
	pip install -U selenium

# ------------------------------------------------------------  # 60個

有時網站沒回應，程式看起來像當掉。

response = requests.get(url, timeout=10)
這樣最多等 10 秒。



Python IDLE 按鍵繼續的寫法

input("按 Enter 繼續...")

# ------------------------------------------------------------  # 60個

from time import localtime
from time import strftime
now_time = strftime("%Y-%m-%d %H:%M:%S", localtime())  # 記錄目前時間
data = [["時間", "匯率"], [now_time, currency_rate]]  # 準備寫入檔案資料
print("寫入資料 :", data)

# ------------------------------------------------------------  # 60個

廢棄使用的套件

twder
yfinance

但是可以去看他的程式

# ------------------------------------------------------------  # 60個

# 應用：新台幣國際匯率查詢

currencies = {
    "美金": "USD",
    "美元": "USD",
    "港幣": "HKD",
    "英鎊": "GBP",
    "澳幣": "AUD",
    "加拿大幣": "CAD",
    "加幣": "CAD",
    "新加坡幣": "SGD",
    "新幣": "SGD",
    "瑞士法郎": "CHF",
    "瑞郎": "CHF",
    "日圓": "JPY",
    "日幣": "JPY",
    "南非幣": "ZAR",
    "瑞典幣": "SEK",
    "紐元": "NZD",
    "紐幣": "NZD",
    "泰幣": "THB",
    "泰銖": "THB",
    "菲國比索": "PHP",
    "菲律賓幣": "PHP",
    "印尼幣": "IDR",
    "歐元": "EUR",
    "韓元": "KRW",
    "韓幣": "KRW",
    "越南盾": "VND",
    "越南幣": "VND",
    "馬來幣": "MYR",
    "人民幣": "CNY",
}  # 幣別字典
keys = currencies.keys()
tlist = ["現金買入", "現金賣出", "即期買入", "即期賣出"]
currency = "美元"
show = currency + "匯率：\n"
print(show)

keys = currencies.keys()
tlist = ["現金買入", "現金賣出", "即期買入", "即期賣出"]
currency = "\u52A0\u62FF\u5927\u5E63"  # @param ['美元', '港幣', '英鎊', '澳幣', '加拿大幣', '加幣', '新加坡幣', '瑞士法郎', '日幣', '南非幣', '瑞典幣' , '紐幣' ,'泰銖' ,'菲律賓幣' ,'印尼幣' ,'歐元' ,'韓元' , '越南盾' ,'越南幣' ,'馬來幣' ,'人民幣']
show = currency + "匯率：\n"
print(show)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

找 User-Agent

模擬瀏覽器發送請求。

直接在網址列輸入：
chrome://version/

直接用網站查
網址列輸入：
https://whatismybrowser.com/detect/what-is-my-user-agent

或
https://httpbin.org/user-agent


在 Chrome 要去哪裡找User-Agent？

右鍵/檢查/Network
(Filter要清空)
按F5
選Name下的第一項 看 Headers（標頭） 找 Request Headers（要求標頭）
找：
User-Agent: 
Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36

# ------------------------------  # 30個

在 FireFox 要去哪裡找User-Agent？

右鍵/檢測/網路
(Filter要清空)
按F5
選第一項 看 檔頭 找 請求標頭
找：
User-Agent: 
Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:159.0) Gecko/20100101 Firefox/159.0

# ------------------------------------------------------------  # 60個

pypi
pypi網站可以看到目前套件的最新版本
https://pypi.org/project/requests/
https://pypi.org/project/hellohowareyou/0.0.1/
https://pypi.org/project/mypythoncommon/
https://pypi.org/project/mypythoncommon/0.0.1/

# ------------------------------------------------------------  # 60個

取得圖表的資料的範圍

# 1. 取得當前的 axes 物件
ax = plt.gca()  # gca 代表 Get Current Axes

# 2. 獲取目前圖表的真實資料座標邊界
x_min, x_max = ax.get_xlim()
y_min, y_max = ax.get_ylim()

print(f"目前圖表的 X 軸資料範圍是: {x_min} 到 {x_max}")
print(f"目前圖表的 Y 軸資料範圍是: {y_min} 到 {y_max}")

# ------------------------------------------------------------  # 60個

Python 取得 套件位置

print(twder.__file__)
C:\Users\070601\AppData\Local\Programs\Python\Python311\Lib\site-packages\twder\__init__.py

Python 套件位置
"C:\Users\070601\AppData\Local\Programs\Python\Python311\Lib\site-packages\twder\api.py"

Python 套件其實就是程式碼。
修改後只要存檔就好，執行時自然會用到新程式碼

site-packages\twder\api.py
看原始碼怎麼寫，甚至直接修改它。

因為 Python 套件幾乎都是開放原始碼的，你安裝下來後就等於拿到了作者全部的程式。這也是為什麼 Python 特別適合研究別人是怎麼做出某個功能的。

# ------------------------------------------------------------  # 60個

yolo 停車場車牌辨識
https://ithelp.ithome.com.tw/articles/10343595

词频（term frequency，TF）

Http 狀態碼

1xx : 資訊
2xx : 成功
3xx : 重新導向
4xx : 前端請求錯誤
5xx : 後端處理有問題

python

舊 : ix		新 loc iloc

ix is deprecated in v0.20.0 and replaced by loc, iloc.

# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

PyPI Package Author

------------------------------
[1. 準備檔案]
------------------------------

套件名稱：mypythoncommon, 資料夾放在 D:\_git\vcs\_4.python\import_module\_PyPI_Package_Author 之下

建立資料夾：
_PyPI_Package_Author/
│
├─ mypythoncommon/
│  └─ __init__.py
│
├─ README.md
├─ pyproject.toml
└─ LICENSE

檔案內容：
mypythoncommon/__init__.py
README.md
pyproject.toml  // 這是現在 Python 套件的標準設定檔，若有改版，修改此檔即可，後續編譯上傳動作相同

[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "mypythoncommon"
version = "0.0.1"
authors = [
  { name="David" }
]
description = "My first Python package"
readme = "README.md"
requires-python = ">=3.8"

classifiers = [
    "Programming Language :: Python :: 3",
    "Operating System :: OS Independent",
]

------------------------------
[2. 編譯與上傳]
------------------------------

在 D:\_git\vcs\_4.python\import_module\_PyPI_Package_Author 之下

指令1：pip install .  // 安裝目前資料夾的套件
指令2：pip install build twine  // 安裝發布工具, build 負責打包, twine 負責上傳。
指令3：python -m build  // 產生發布檔案

在專案目錄產生：
dist/
│
├─ mypythoncommon-0.0.1-py3-none-any.whl
└─ mypythoncommon-0.0.1.tar.gz

這兩個就是要上傳的套件。

------------------------------
[3. 在PYPI上建立API Token]
------------------------------
登入 PyPI。
找到：
Account Settings
API Tokens
Add API Token
產生：
pypi-xxxxxxxxxxxxxxxxxxxx

------------------------------
[4. 發布]
------------------------------
指令4：twine upload dist/*
或者
指令4：python -m twine upload dist/*
或者
指令4：python -m twine upload dist/* --verbose

輸入 API token

打開：
https://pypi.org/project/mypythoncommon/
https://pypi.org/project/mypythoncommon/0.0.1/
https://pypi.org/project/mypythoncommon/0.0.2/
https://pypi.org/project/mypythoncommon/0.0.3/
就能看到了。

------------------------------
[5. 使用方法]
------------------------------

pip install mypythoncommon
import mypythoncommon
mypythoncommon.say()

安裝後, 套件位置 :
Tango
C:\Users\bunsh\AppData\Roaming\Python\Python312\site-packages\mypythoncommon

------------------------------
[6. 其他]
------------------------------

我的建議
你第一次不要直接發正式 PyPI。

先發到：
https://test.pypi.org
這是 PyPI 官方測試站。
流程幾乎一樣。
但不會污染正式的 PyPI。

等你成功完成：

建立套件
↓
打包
↓
發布
↓
pip install
↓
import 使用
整個流程跑通一次後，再發到正式 PyPI。

這是大部分 Python 開發者第一次發布套件時採用的方式。這樣即使套件只有一句：

print("Hello, how are you")
你也已經完成了「成為 PyPI 套件作者」這件事。😄

_PyPI_Package_Author\
│
├─ pyproject.toml
├─ README.md
│
└─ mypythoncommon\
    └─ __init__.py

Processing d:\_git\vcs\_4.python\_PyPI_Package_Author
Building wheel for mypythoncommon
Successfully installed mypythoncommon-0.0.1

# ------------------------------  # 30個

------------------------------
[6. 刪除 pypi 套件]
------------------------------

我在pypi上建了一個新套件，要如何把舊套件移除呢?

刪除整個套件（Project）
登入 PyPI
點選 Your Projects
找到要刪除的套件
點 Manage
點 Settings
捲到最下面
找到 Delete Project
輸入套件名稱確認
按下刪除

Note : 之後重新建立同名套件時，也不能重複使用之前發過的檔名與版本號

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

import sys
import requests
import re
from bs4 import BeautifulSoup

def get_html_data1(url):
    print('取得網頁資料: ', url)
    resp = requests.get(url)
    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if resp.status_code != requests.codes.ok:
        print('讀取網頁資料錯誤, url: ', resp.url)
        return None
    else:
        return resp

print('BeautifulSoup 測試 1')

url = 'https://pornav.co/'
html_data = get_html_data1(url)
if html_data:
        soup = BeautifulSoup(html_data.text, 'html.parser')
        #print(soup.prettify())  #prettify()這個函數可以將DOM tree以比較美觀的方式印出。

        print("取得網頁標題", soup.title)

        print('搜尋網頁中的 jpg圖片連結')
        regex = re.compile('.*\.jpg')
        imglist = soup.find_all("img", {"src":regex})
        for img in imglist:
            print(img["src"])
        
else:
        print('無法取得網頁資料')



print('BeautifulSoup 測試 作業完成')

# ------------------------------------------------------------  # 60個

你遇到的錯誤是因為 google.colab 這個模組只存在於 Google Colab 的雲端環境，
在本機的 Python (例如你用的 IDLE) 裡並沒有這個套件，所以會出現 ModuleNotFoundError。

為什麼會這樣？
Google Colab 是 Google 提供的雲端 Jupyter Notebook 平台，
裡面內建了 google.colab 模組，讓你可以掛載 Google Drive (drive.mount('/content/drive'))。

在本機 Python 環境下，這個模組不存在，因此不能直接 from google.colab import drive。

如果你真的要用 google.colab：
那就必須在 Google Colab 平台上執行程式，而不是在本機的 IDLE。


如果你只是要在本機存取 Google Drive 檔案：
安裝 PyDrive 或 gdown 套件。
pip install pydrive gdown
使用 PyDrive 進行 OAuth 驗證後存取檔案，或用 gdown 直接下載 Google Drive 上的檔案。

# ------------------------------------------------------------  # 60個

Matplotlib 內建的色系
viridis	黃綠藍紫色系
magna	橘紅紫色系
Reds	紅色系
Blues	藍色系
Greens	綠色矽
Greys	灰色系
rainbow	彩色


# ------------------------------------------------------------  # 60個

plt.savefig('tmp_event.png', dpi=300) 	# 將圓餅圖出成圖片，檔名為event.png 

# ------------------------------------------------------------  # 60個

建立 Python虛擬環境

Python venv(Virtual Environment)，用於建立及管理虛擬環境，
虛擬環境可以讓你在同一台電腦上管理多個Python專案，
每個專案都可以擁有獨立的套件和dependencies，避免不同專案之間的衝突。

1.
建立虛擬環境：
打開終端機，使用以下命令建立一個名為 "venv_test1" 的虛擬環境
python -m venv venv_test1
這個命令會在當前目錄中創建一個新的虛擬環境。

2.
進入虛擬環境：
在終端機中，使用以下命令進入虛擬環境：
venv_test1\Scripts\activate
成功之後你的終端機最前面會有一個（venv_test1)

3.
安裝套件：
pip install xxxxxxx

4.
離開虛擬環境：
deactivate

# ------------------------------------------------------------  # 60個

# ch13_8.ipynb
class Banks():
    ''' 定義銀行類別 '''
    
    def __init__(self, uname):              # 初始化方法
        self.__name = uname                 # 設定私有存款者名字
        self.__balance = 0                  # 設定私有開戶金額是0
        self.__title = "Taipei Bank"        # 設定私有銀行名稱

    def save_money(self, money):            # 設計存款方法
        self.__balance += money             # 執行存款
        print("存款 ", money, " 完成")      # 列印存款完成

    def withdraw_money(self, money):        # 設計提款方法
        self.__balance -= money             # 執行提款
        print("提款 ", money, " 完成")      # 列印提款完成

    def get_balance(self):                  # 獲得存款餘額
        print(self.__name.title(), " 目前餘額: ", self.__balance)

    def bank_title(self):                   # 獲得銀行名稱
        return self.__title

class Shilin_Banks(Banks):
    ''' 定義士林分行 '''
    def __init__(self, uname):
        self.title = "Taipei Bank - Shilin Branch"  # 定義分行名稱
    def bank_title(self):                   # 獲得銀行名稱
        return self.title

jamesbank = Banks('James')                  # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
jamesbank.save_money(500)                   # 存錢
jamesbank.get_balance()                     # 列出存款金額
hungbank = Shilin_Banks('Hung')             # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bank_title())   # 列印銀行名稱



# ch13_9.ipynb
from banks import Banks                 # 導入banks模組的Banks類別

jamesbank = Banks('James')              # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
jamesbank.save_money(500)               # 存錢
jamesbank.get_balance()                 # 列出存款金額


# ch13_10.ipynb
# 導入banks模組的Banks和Shilin_Banks類別
from banks import Banks, Shilin_Banks       

jamesbank = Banks('James')              # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
jamesbank.save_money(500)               # 存錢
jamesbank.get_balance()                 # 列出存款金額
hungbank = Shilin_Banks('Hung')         # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bank_title())   # 列印銀行名稱


# ch13_11.ipynb
from banks import *                     # 導入banks模組所有類別     

jamesbank = Banks('James')              # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
jamesbank.save_money(500)               # 存錢
jamesbank.get_balance()                 # 列出存款金額
hungbank = Shilin_Banks('Hung')         # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bank_title())   # 列印銀行名稱

# ch13_12.ipynb
import banks                            # 導入banks模組     

jamesbank = banks.Banks('James')        # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
jamesbank.save_money(500)               # 存錢
jamesbank.get_balance()                 # 列出存款金額
hungbank = banks.Shilin_Banks('Hung')   # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bank_title())   # 列印銀行名稱

# ------------------------------------------------------------  # 60個

class Banks():
    # 定義銀行類別

    def __init__(self, uname):              # 初始化方法
        self.__name = uname                 # 設定私有存款者名字
        self.__balance = 0                  # 設定私有開戶金額是0
        self.__bankname = "Taipei Bank"     # 設定私有銀行名稱

    def save_money(self, money):            # 設計存款方法
        self.__balance += money             # 執行存款
        print("存款 ", money, " 完成")      # 列印存款完成

    def withdraw_money(self, money):        # 設計提款方法
        self.__balance -= money             # 執行提款
        print("提款 ", money, " 完成")      # 列印提款完成

    def get_balance(self):                  # 獲得存款餘額
        print(self.__name.title(), " 目前餘額: ", self.__balance)

hungbank = Banks('hung')                    # 定義物件hungbank
hungbank.get_balance()
hungbank.__balance = 10000                  # 類別外直接竄改存款餘額
hungbank.get_balance()

# ------------------------------------------------------------  # 60個

# ch12_13.ipynb
class Banks():
    # 定義銀行類別

    def __init__(self, uname):              # 初始化方法
        self.__name = uname                 # 設定私有存款者名字
        self.__balance = 0                  # 設定私有開戶金額是0
        #self.__bankname = "Taipei Bank"     # 設定私有銀行名稱
        self.bankname = "Taipei Bank"       # 設定公有銀行名稱
        self.__rate = 30                    # 預設美金與台幣換匯比例
        self.__service_charge = 0.01        # 換匯的服務費

    def save_money(self, money):            # 設計存款方法
        self.__balance += money             # 執行存款
        print("存款 ", money, " 完成")      # 列印存款完成

    def withdraw_money(self, money):        # 設計提款方法
        self.__balance -= money             # 執行提款
        print("提款 ", money, " 完成")      # 列印提款完成

    def get_balance(self):                  # 獲得存款餘額
        print(self.__name.title(), " 目前餘額: ", self.__balance)

    def usa_to_taiwan(self, usa_d):         # 美金兌換台幣方法
        self.result = self.__cal_rate(usa_d)
        return self.result

    def __cal_rate(self,usa_d):             # 計算換匯這是私有方法
        return int(usa_d * self.__rate * (1 - self.__service_charge))

    def bank_title(self):                   # 獲得銀行名稱
        #return self.__bankname
        return self.bankname

class Shilin_Banks(Banks):
    # 定義士林分行
    def __init__(self, uname):
        self.bankname = "Taipei Bank - Shilin Branch"  # 定義分行名稱

hungbank = Shilin_Banks('hung')             # 定義物件hungbank
print("我的存款銀行是: ", hungbank.bank_title())

'''
hungbank.save_money(500)
hungbank.get_balance()
'''

jamesbank = Banks('James')                      # 定義Banks類別物件
print("James's banks = ", jamesbank.bankname)   # 列印銀行名稱
hungbank = Shilin_Banks('Hung')                 # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bankname)    # 列印銀行名稱

jamesbank = Banks('James')                  # 定義Banks類別物件
print("James's banks = ", jamesbank.bank_title())  # 列印銀行名稱
hungbank = Shilin_Banks('Hung')             # 定義Shilin_Banks類別物件
print("Hung's banks  = ", hungbank.bank_title())   # 列印銀行名稱

# ------------------------------------------------------------  # 60個

# ch12_29.ipynb
class Geometric():
    def __init__(self):
        self.color = "Green"
class Circle(Geometric):
    def __init__(self,radius):
        super().__init__()
        self.PI = 3.14159
        self.radius = radius
    def getRadius(self):
        return self.radius
    def setRadius(self,radius):
        self.radius = radius
    def getDiameter(self):
        return self.radius * 2
    def getPerimeter(self):
        return self.radius * 2 * self.PI
    def getArea(self):
        return self.PI * (self.radius ** 2)
    def getColor(self):
        return color

A = Circle(5)
print("圓形的顏色 : ", A.color)
print("圓形的半徑 : ", A.getRadius())
print("圓形的直徑 : ", A.getDiameter())
print("圓形的圓周 : ", A.getPerimeter())
print("圓形的面積 : ", A.getArea())
A.setRadius(10)
print("圓形的直徑 : ", A.getDiameter())


# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個


tk的變數宣告
變數宣告
radioValue = tk.IntVar()
num1=tkinter.DoubleVar()
radioValue1 = tk.BooleanVar()
var=tk.StringVar()

取得變數的值
radioValue.get()
num1.get()
radioValue1.get()
var.get()

tk的3種元件的位置管理方式
pack place gird

不可以pack+grid

可以 place+pack 或  place+grid


# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個




"""
**Source** Kevin Markham https://github.com/justmarkham/python-reference

"""

在 python2.x 中，使用 python3.x 的寫法:

from __future__ import print_function
from __future__ import division
from __future__ import with_statement
from __future__ import absolute_import
from __future__ import unicode_literals

# ------------------------------------------------------------  # 60個

#useless
mpl.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
mpl.rcParams["axes.unicode_minus"] = False

pandas.plot是matplotlib.pyplot.plot的简单包装

.ix is deprecated. Please use
.loc for label based indexing or   <= 用這個 
.iloc for positional indexing


#np算4分位數
print("25th percentile =", np.percentile(height, 25))
print("Median =", np.median(height))
print("75th percentile =", np.percentile(height, 75))

print("字串處理 技巧")

print("教育部統計處資料 很多")
url = "https://stats.moe.gov.tw/files/detail/{}/{}_student.csv"
for year in range(106, 110):
    print(url.format(year, year))

# ------------------------------------------------------------  # 60個
 
        mode = os.lstat(long_filename).st_mode
        if stat.S_ISDIR(mode):
            print('folder')
        elif stat.S_ISREG(mode):
            print('file')
        else:
            # Unknown file type, print a message
            print("Skipping %s" % long_filename)

# ------------------------------------------------------------  # 60個

1. 撈出指定資料夾下所有檔案
2. + 分辨檔案型態
3. + 過濾檔案大小
4. + 過濾影片格式 > 1080p, < 720p 者

搜尋模式:
'全部', '檔案大小', '影像大小', '影片時長', '相似檔名', '零容量檔案'



"""
python / vcs 暫存片段程式

"""


turtle 龜圖學

源码： Lib/turtle.py
https://docs.python.org/zh-tw/3.8/library/turtle.html
https://docs.python.org/zh-tw/3.8/library/turtle.html


for i in [9.4, 9.5, 9.6, 9.7]:
    j= round(i)
    print(j)


    j= round(i, 0)
    j= round(i, 1)
    j= round(i, 1)
    j= round(i, 1)
    j= round(i, 2)
    j= round(i, 2)
    j= round(i, 1)

color('red', 'yellow')

tu.home()

tu.ht()

# ------------------------------------------------------------  # 60個

print(dir(random))

# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

# post 與 payload的寫法 目前不能用
import requests
url = 'http://www.ibon.com.tw/retail_inquiry_ajax.aspx'
payload = {'strTargetField': 'COUNTY', 'strKeyWords': '南投縣'}
html = requests.post(url, data=payload)
html.encoding='utf-8'

url = 'http://www.ibon.com.tw/retail_inquiry.aspx#gsc.tab=0'
r = requests.get(url)
r.encoding = 'utf-8'
html = BeautifulSoup(r.text, 'html.parser')

# ------------------------------------------------------------  # 60個

用 hist 與 boxplot畫 常態分佈

# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個

Seaborn常见图形绘制（kdeplot、distplot）

seaborn是基于matplotlib的Python可视化库，在matplotlib的基础上进行了更高级的API封装，从而使得作图更加容易，不需要经过大量的调整就能让图变得精致好看。

一、kdeplot（核密度估计图）

核密度估计（kernel density estimation）是在概率论中用来估计未知的密度函数，属于非参数检验的方法之一。通过核密度估计图可以比较直观地看出数据样本本身的分布特征。

通过一些具体的例子来学习kdeplot的参数用法：

在这里插入图片描述

cut参数：表示绘制的时候，切除带宽往数轴极限值的多少（默认为3）

在这里插入图片描述

cumulative参数：是否绘制累积分布

在这里插入图片描述

shade参数：若为True，则在kde曲线下面的区域进行阴影处理，color空值曲线和阴影的颜色

在这里插入图片描述

vertical参数：表示以X轴进行绘制还是以Y轴进行绘制

在这里插入图片描述
二元kde图像

在这里插入图片描述

cbar参数：添加一个颜色棒（颜色棒在二元kde图像中才有）

在这里插入图片描述
二、displot

distplot()集合了matplotlib的hist()与核密度函数kdeplot()的功能，增加了rugplot分布观察条显示与利用scipy库fit拟合参数分布的新颖用途。具体用法如下：

hist()表示直方图，又叫做质量分布图。通过表示沿数据范围形成封箱，然后绘制条形以显示落入每个分箱贯彻的次数的数据分布。

在这里插入图片描述

可以通过hist和kde参数调节是否显示直方图及和密度估计（默认hist，kde均为True）

在这里插入图片描述

bins：int或list，控制直方图的划分

在这里插入图片描述

rug：控制是否生成观测数值的小细条

在这里插入图片描述

fit：控制拟合的参数分布图形，能够直观地评估它与观察数据的对应关系（黑色线条为确定的分布）

在这里插入图片描述

hist_kws,kde_kws,rug_kws,fit_kws参数接收字典类型，可以自行定义更多高级样式

在这里插入图片描述

norm_hist：若为True，则直方图高度显示密度而非计数（含有KDE图形中默认为True）

# ------------------------------------------------------------  # 60個

取子字符串有两种方法，使用[]索引或者切片运算法[:]，这两个方法使用面非常广

bunshue <noreply@github.com>

RE: [bunshue/vcs] fb02f3: david modify vcs code

生策會 <ibmi@ibmi.org.tw>

NVIDIA Developer Relations <news@nvidia.com>

Synology Newsletter <noreply@news.synology.com>

下載本書客製化Python套件的超連結
Google Drive:

https://drive.google.com/file/d/1EkUZPiNGmCNxzEPtDNkffyz5ngmLWa3M/view?usp=sharing

MEGA Drive:

https://mega.nz/file/KQVlRAhR#c7-tWIJ6Kzz7tcTkYHd1kmr8oDAicupkSCO9tO4O470

# ------------------------------------------------------------  # 60個

Day 1_Data_Preprocessing python版本适配问题 #109 
 
enc.get_feature_names在python3版本上跑不通，可以替换成 enc.get_feature_names_out

接下來四天是一個小單元，我們做一個簡單的小練習，要做一個可以辨識貓狗的模型，用於訓練的資料集是由Kaggle所提供，一個資料分析辨識的競賽平台，不過在Microsoft網站有提供下載，內有解析度不定的貓狗圖片各12500張，請下載然後解壓縮出來，跟你的ipynb檔案放在一起。

----------------暫存文字雲 ST----------------

Qtime

用comport知道ims相機有接上 但 USB無ims影像
若能做到 將ims主機軟體重置 看會不會有效 此時 PC軟體要重抓USB影像

安裝驗證(IQ)、操作驗證(OQ)、性能驗證(PQ)

距今多久程式 或許 存成csv檔 用python處理 後用vcs表示出來

晴空匯火災	2024/5/27

----------------暫存文字雲 SP----------------

plt.title("軸範圍: " + str(plt.axis()))

#marker
plt.plot(days, celsius_min, "r-o",
         days, celsius_max, "g--o")

plt.savefig("Celsius.svg")

plt.savefig("Celsius.pdf")

# x 軸刻度用文字
labels = ["鼠", "牛", "虎", "兔", "龍", "蛇"]
index = np.arange(len(labels))
plt.xticks(index, labels)

# 指定刻度數值
plt.xticks(range(0, 25, 2))
plt.yticks(range(15, 35, 3))

locs1, labels = plt.xticks()
locs2, labels = plt.yticks()
plt.title(str(locs1) + "\n" + str(locs2))

# ------------------------------------------------------------  # 60個

面板上三類 Button LED燈號

1. 僅Button : Start / Smart / Brighten / Darken / Metering
2. GPIO控制LED亮暗 : RED / 亮度1~5 / CEN / AVG / AUTO
3. 恆亮LED : Start / Smart / Brighten / Darken / Metering

# ------------------------------------------------------------  # 60個

18+
https://garageplay.tw/plus/news/2?cp=setn7d&tk=st-cpc-gpm-lk-2407191-vod

# ------------------------------------------------------------  # 60個

"""
from pydub import AudioSegment  # 載入 pydub 的 AudioSegment 模組

mp3_filename = 'D:/_git/vcs/_1.data/______test_files1/_mp3/16.監獄風雲.mp3'
song = AudioSegment.from_mp3(mp3_filename)  # 讀取 mp3 檔案
song.export("aaaa.wav", format="wav")  # 轉換並儲存為 wav
"""








chrome://version/

Google Chrome	127.0.6533.73 (正式版本) (64 位元) (cohort: Stable) 
修訂版本	b59f345ebd6c6bd0b5eb2a715334e912b514773d-refs/branch-heads/6533@{#1761}
作業系統	Windows 10 Version 22H2 (Build 19045.4651)
JavaScript	V8 12.7.224.16
使用者代理程式	Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36
命令列	"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" --disable-features=RendererCodeIntegrity --flag-switches-begin --flag-switches-end
可執行檔的路徑	C:\Program Files (x86)\Google\Chrome\Application\chrome.exe
設定檔路徑	C:\Users\070601\AppData\Local\Google\Chrome\User Data\Default
使用中的變化版本	e61eae14-ca7d8d80
bb437d9a-377be55a
f69863c5-ca7d8d80
45bb09c-ca7d8d80
f6c95bed-f5e2d583


        self.text = tkinter.Text(root)
        self.text.place(y=220)

    #text = self.text.get(1.0, tkinter.END)  # 取得信件內容


self.text.insert(tkinter.END, "傳送錯誤\n")

        self.entryPass = tkinter.Entry(root, show="*")


        self.entryPort = tkinter.Entry(root)
        self.entryPort.insert(tkinter.END, "25")


i = 1
for path in os.sys.path:  # 使用os模組
    print(i, " ", path)
    print("<br>")
    i = i + 1

# ------------------------------------------------------------  # 60個

製作不一樣權重的 random

        weight = 40
        weight = 60
        if random.randint(1,100) > weight:
            canvas.move(item2, 5, 0)  # item2 x軸移動5像素, y軸移動0像素
            item2Loc += 1
        else:
            canvas.move(item1, 5, 0)  # item1 x軸移動5像素, y軸移動0像素
            item1Loc += 1

# ------------------------------------------------------------  # 60個

print('裁剪資料成字典')

std_data = dict()
    lines = f.readlines()
    for line in lines:
        no, name = line.rstrip('\n').split(',')
        std_data[no] = name
print(std_data)

# ------------------------------------------------------------  # 60個

tk
window.minsize(600, 480)	# 可拉大 不可縮小

tk.Label(window, text = "標準版顯示訊息").pack()

print("# ------------------------------------------------------------  # 60個")  # 60­э

img_url = "https://upload.wikimedia.org/wikipedia/commons/8/8b/%E8%A5%BF%E8%9E%BA%E5%A4%A7%E6%A9%8B_%28cropped%29.jpg"

    # csv 轉 html
    # 將資料轉成data字典物件
    f = open("tmp_Masks.csv", encoding="utf-8")
    data = csv.DictReader(f)

    # 若有 tmp_Masks.html 網頁即刪除
    if os.path.exists("tmp_Masks.html"):
        os.remove("tmp_Masks.html")

    # 使用附加模式建立tmp_Masks.html網頁
    fH = open("tmp_Masks.html", "a", encoding="utf-8")
    # 寫入網頁表格標題
    fH.write('<meta charset="utf-8" /><table border="1">')
    fH.write(
        "<tr>\
                 <th>醫事機構名稱</th>\
                 <th>醫事機構地址</th>\
                 <th>醫事機構電話</th>\
                 <th>成人口罩剩餘數</th>\
                 <th>兒童口罩剩餘數</th>\
                 <th>路線規劃</th>\
              </tr>"
    )
    # 印出查詢的健保特約機構口罩剩餘數量明細資料
    for row in data:
        address = row["醫事機構地址"]
        # 判斷地址與搜尋地址是否吻合
        if search in address:
            # 不顯示成人以及兒童口罩賣完的診所
            if row["成人口罩剩餘數"] != 0 and row["兒童口罩剩餘數"] != 0:
                print("藥局名稱:", row["醫事機構名稱"])
                print("藥局地址:", row["醫事機構地址"])
                print("藥局電話:", row["醫事機構電話"])
                print("成人口罩剩餘數:", row["成人口罩剩餘數"])
                print("兒童口罩剩餘數:", row["兒童口罩剩餘數"])
                print("=" * 50)
                # 將資料寫入 tmp_Masks.html
                fH.write("<tr>")
                fH.write("<td>" + row["醫事機構名稱"] + "</td>")
                fH.write("<td>" + row["醫事機構地址"] + "</td>")
                fH.write("<td>" + row["醫事機構電話"] + "</td>")
                fH.write("<td>" + row["成人口罩剩餘數"] + "</td>")
                fH.write("<td>" + row["兒童口罩剩餘數"] + "</td>")
                fH.write(
                    '<td><a href="https://www.google.com/'
                    + "maps/search/"
                    + row["醫事機構地址"]
                    + '">路線規劃</a></td>'
                )
                fH.write("</tr>")
    fH.write("</table>")
    # 關閉檔案
    fH.close()
    f.close()

# ------------------------------------------------------------  # 60個

python套件分類

數學		SciPy, NumPy
數據分析	Pandas
圖形處理	matplotlib, seaborn
編輯器		Spyder Jupyter Notebook
網路		Bokeh
機器學習	scikit-learn
自然語言	NLTK

ims_qc_database
zip	41MB


序號格式(13碼, 1英7數1英4數)
Ex: N2201001A0001

\\192.168.1.231\\ims_qc_database\\ims_qc_database.exe

M:\ims_qc_database\QC\csv

giphy10-ezgif.com-optimize.gif

命令 pyinstaller -F ims_qc_database.py

資料表欄位型別(4)

# ------------------------------------------------------------  # 60個

    elif k == ord('r'):
        draw = np.zeros((h,w,4), dtype='uint8')

GET  爬蟲，取得網站的靜態資料
POST 爬蟲，提出要求向對方索取資料



       X0 1 2 3
      Y+-+-+-+-+
      0| | | | |
       +-+-+-+-+
      1| | | | |
       +-+-+-+-+
      2| | | | |
       +-+-+-+-+
      3| | | | |
       +-+-+-+-+"""


 X0 1 2 3
Y+-+-+-+-+
0| | | | |
 +-+-+-+-+
1| | | | |
 +-+-+-+-+
2| | | | |
 +-+-+-+-+
3| | | | |
 +-+-+-+-+

# ------------------------------------------------------------  # 60個

# 取出檔案副檔名，統一轉小寫並去除開頭的'.'字元
ext = os.path.splitext(ffname)[-1].lower().replace('.', '')
print('副檔名', ext)

# ------------------------------------------------------------  # 60個

集合的方法：
交集		a.intersection(b)		a&b
聯集		a.union(b)			a|b
差集		a.difference(b)			a-b
對稱差集	a.symmetric_difference(b)	a^b

常用的檔案操作方法

read(size)
readline(size)
readlines(size)
readable()	檔案是否可讀取，回傳TF
writable()	檔案是否可寫入，回傳TF
write(文字內容)
writelines(文字內容串列)
tell()
seek(偏移量, 起始位置)
close()

opencv PIL 之一些CCRR操作，不用顯示出來，文字寫出來就好

是否任意matplotlib之圖皆可化為海生?

python
https://medium.com/seaniap/matplotlib%E8%B3%87%E6%96%99%E8%A6%96%E8%A6%BA%E5%8C%96-2-%E6%9F%B1%E7%8B%80%E5%9C%96%E8%88%87%E7%9B%B4%E6%96%B9%E5%9C%96-316c7f17f199

目前電腦語音有問題
win10 可播放中英文
win7 僅可播放英文
python / vcs 都一樣

python+webcam+win10 OK

python+webcam+win7 fail



# ------------------------------------------------------------  # 60個

/**********************************************************
 * Filename	:	data_python.c
 * Description	:	python 相關資料
 **********************************************************/
Jupyter Notebook 是 Python 的前端界面

Jupyter 前身叫做 IPython
Jupyter。名稱的由來是
    Julia-Python-R 三種開放式的程式語言混合
    發音就是「木星」 (Jupiter), 取伽利略當時觀察木星衛星, 筆記完全開放那種精神。



# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個




# ------------------------------------------------------------  # 60個



# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

匿名函式 lambda
lambda 函式是「只有一行」的函式，可以用來處理一些小型函式，就可以不用為了一小段程式碼，額外新增一個有名稱的函式，這篇教學將會介紹 Python 的匿名函式。


python運算
/：除法
//：整除法
**：次方


# ------------------------------------------------------------  # 60個


Python - 知名

Jieba 中文斷詞工具  結巴中文分詞

# ------------------------------------------------------------  # 60個

完整的Python教學網站

Python教學
http://tw.gitbook.net/python/index.html

http://tw.gitbook.net/index.html

https://matplotlib.org/

----------------wwww----------------

百度搜索語法範例
https://dict.baidu.com/s?wd=python
https://dict.baidu.com/s?wd=python

帶參數的GET請求
html_data = requests.get(url, headers = headers)	自訂請求表頭
html_data = requests.get(url, params = params)		增加 URL 查詢參數
html_data = requests.get(url, verify = False)		不合格憑證
html_data = requests.get(url, cookies = cookies)
html_data = requests.get(url = url, params = params)
html_data = requests.get(url = url, cookies={'over18': '1'})
html_data = requests.get(url, headers = header, timeout = timeout)

共13種參數
params	data		json	headers	cookies	files	auth
timeout	allow_redirects	proxies	verify	stream	cert

timeout	等待逾時
# 等待 3 秒無回應則放棄
requests.get('http://github.com/', timeout = 3)

data 讓使用者填入資料
verify 不合格憑證
requests 遇到這種伺服器就容易會出現 requests.exceptions.SSLError 這樣的錯誤，解決的方式就是加上 verify=False，關閉 requests 的憑證檢查功能：
# 關閉憑證檢查
r = requests.get('https://my.server.com/', verify = False)

auth 指定帳號與密碼

# 需要帳號登入的網頁
r = requests.get('https://api.github.com/user', auth=('user', 'pass'))

files 上傳檔案

若要將自己設定的 cookies 放進 GET 請求中送給伺服器，可以這樣寫：
# 設定 cookie
my_cookies = dict(my_cookie_name='G. T. Wang')
# 將 cookie 加入 GET 請求
r = requests.get("http://httpbin.org/cookies", cookies = my_cookies)

Response 物件 		說明
url 			資源的 URL 位址。
content 		回應訊息的內容 ( bytes )。
text 			回應訊息的內容字串 ( str )。
raw 			原始回應訊息串流 ( bytes )。
status_code 		回應的狀態 ( int )。
encoding 		回應訊息的編碼。
headers 		回應訊息的標頭 ( dict )。
cookies 		回應訊息的 cookies ( dict )。
history 		請求歷史 ( list )。
json() 			將回應訊息進行 JSON 解碼後回傳 ( dict )。
rasise_for_status()	檢查是否有例外發生，如果有就拋出例外。

取得response後, 透過parser轉換成BeautifulSoup比較好處理的格式:
soup = BeautifulSoup(resp.text, 'html.parser')
soup是獲得的文件物件, html.parser是支援的parser.
關於parser, 比較常見的parser有這些:
html.parser
html5lib
lxml

----------------wwww----------------

postman使用
https://ithelp.ithome.com.tw/articles/10275113

# 一種可以在網路上自動抓取資料的工具，又稱「網路爬蟲」(Web Crawler)

BeautifulSoup有提供兩種解析器，一種是html.parser，另一種是xml，因為現在抓到的是HTML，所以選html.parser。
解析原始碼後，會返回一個DOM tree的物件，初始位置在文件的root，之後就是對這個物件去操作。
prettify()這個函數可以將DOM tree以比較美觀的方式印出。

資料型態轉換 (Casting)

將變數強制轉成我們要的變數型態。
int()：將任何的資料型態轉為int
float()：將任何的資料型態轉為float
str()：將任何的資料型態轉為string

# ------------------------------------------------------------  # 60個

字串長度

使用len()得到字串的長度，回傳的是一個數字。
第n個字元

將字串視為一個由字元所組成的列表(明天就會講)，每個數字都有索引值，索引值從0開始。

如果要取得第n個字元的話，就是str[n-1]。
切割字串

str[n:m]可以切割從n到m-1的子字串。
取代字串

str.replace("A", "B")將字串中所有的"A"都取代成"B"。
分割字串

str.split(",")用逗號將字串分割成好幾個小區塊，並回傳一個字串的陣列。
連接字串

# ------------------------------------------------------------  # 60個

matplotlib.pyplot.figure(num=None, figsize=None, dpi=None, *, facecolor=None, edgecolor=None, frameon=True, FigureClass=<class 'matplotlib.figure.Figure'>, clear=False, **kwargs)

matplotlib.pyplot.figure
無法全螢幕
無法指定視窗顯示位置

#設定圖表在整個視窗的位置與大小
x_st = 0.15
y_st = 0.10
w = 0.7
h = 0.3
pic2 = fig.add_axes([x_st, y_st, w, h])
#pic2.set_xlabel('Time [s]')

# ------------------------------------------------------------  # 60個

# The function for finding a key in the list 
def linearSearch(lst, key):
    for i in range(len(lst)): 
        if key == lst[i]:
            return i
  
    return -1
    
try:
    number = eval(input("Enter a number: "))
    print("The number entered is", number)
except NameError as ex:
    print("Exception:", ex)

# ------------------------------------------------------------  # 60個

 [第 16 天] 網頁解析 
https://ithelp.ithome.com.tw/articles/10186119

完美解決爬蟲時遇到的'NoneType' object has no attribute 'find'或'NoneType' object has no attribute 'find_all'問題
https://www.twblogs.net/a/5eeff4821e58dca42b87ccf1
 
matplotlib.pyplot.figure(num=None, figsize=None, dpi=None, *, facecolor=None, edgecolor=None, frameon=True, FigureClass=<class 'matplotlib.figure.Figure'>, clear=False, **kwargs)

matplotlib.pyplot.figure
無法全螢幕
無法指定視窗顯示位置

#設定圖表在整個視窗的位置與大小
x_st = 0.15
y_st = 0.10
w = 0.7
h = 0.3
pic2 = fig.add_axes([x_st, y_st, w, h])
#pic2.set_xlabel('Time [s]')

subplots設定
plt.subplots(ncols=2, figsize=(12, 8))

Matplotlib官網
https://matplotlib.org/stable/index.html
https://matplotlib.org/stable/plot_types/index.html
https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html#examples-using-matplotlib-pyplot-imshow

# ------------------------------------------------------------  # 60個

一些python網頁

https://www.runoob.com/w3cnote/python-pip-install-usage.html

https://learn.microsoft.com/zh-tw/visualstudio/python/tutorial-working-with-python-in-visual-studio-step-05-installing-packages?view=vs-2022

https://fynn90.github.io/2018/02/01/PIL%E5%85%A5%E9%97%A8%E6%95%99%E7%A8%8B/

https://www.runoob.com/matplotlib/matplotlib-install.html

# ------------------------------------------------------------  # 60個

四種定位方法
find()
find()函數可以定位符合標籤的第一個節點。

find_all()
find_all()定位符合標籤的所有節點，回傳的是一個列表。

select_one()
select_one()使用CSS選擇器的語法來定位節點。

select()
select()其實就是使用CSS選擇器語法的find_all()。回傳是一個列表。

.py IDLE 只能吃unicode / utf-8  不能吃big5

ssss
https://www.python.org/downloads/

Download the latest version for Windows
Download Python 3.11.1
這是64位的

Download Windows installer (32-bit)


python 机器学习 sklearn——一起识别数字吧
https://blog.csdn.net/weixin_52521533/article/details/123802259?spm=1001.2100.3001.7377&utm_medium=distribute.pc_feed_blog.none-task-blog-hot_rank_bottoming-20.nonecase&depth_1-utm_source=distribute.pc_feed_blog.none-task-blog-hot_rank_bottoming-20.nonecase

Python绘制世界疫情地图

https://blog.csdn.net/wxfighting/article/details/123802999?spm=1001.2100.3001.7377&utm_medium=distribute.pc_feed_blog.none-task-blog-hot_rank_bottoming-3.nonecase&depth_1-utm_source=distribute.pc_feed_blog.none-task-blog-hot_rank_bottoming-3.nonecase



Code . Arts . Travel
python
http://www.jysblog.com/category/coding/python/



https://www.kancloud.cn/thinkphp/python-guide/39428

http://www.codedata.com.tw/python/python-tutorial-the-1st-class-4-unicode-support-basic-input-output/
http://www.runoob.com/python/python-chinese-encoding.html
	
# ------------------------------------------------------------  # 60個

from PIL import Image, ImageFilter

img = Image.open("ABP238.jpg")       #開啟檔案
img.show()                           #顯示檔案

blur_img = img.filter(ImageFilter.GaussianBlur)  #過濾波器
blur_img.save("ABP238222.jpg")      #存檔
blur_img.show()                     #顯示檔案

# ------------------------------------------------------------  # 60個

Python 傳送 email 的三種方式

https://www.itread01.com/content/1541896623.html

http://pythonscraping.com/pages/page1.html
http://www.pythonscraping.com/pages/page3.html

Web Scraping with Python - Collecting Data from the Modern Web
https://github.com/REMitchell/python-scraping/tree/master/v1/chapter5
https://github.com/REMitchell/python-scraping/tree/master/v1/chapter6
https://github.com/REMitchell/python-scraping/tree/master/v1

# ------------------------------------------------------------  # 60個

網站擷取：使用Python（二版）

目錄
前言

第一部 建構擷取程序
第一章 你的第一個擷取程序
第二章 進階HTML解析
第三章 撰寫網站爬行程序
第四章 網站爬行模型
第五章 Scrapy
第六章 儲存資料

第二部 儲存資料
第七章 讀取文件
第八章 清理髒資料
第九章 讀寫自然語言
第十章 表單與登入
第十一章 與擷取相關的JavaScript
第十二章 透過API 爬行
第十三章 影像處理與文字辨識
第十四章 避開擷取陷阱
第十五章 以爬行程序測試你的網站
第十六章 平行擷取網站
第十七章 遠端擷取
第十八章 網站擷取的法規與道德

索引
收回

# ------------------------------------------------------------  # 60個

有关Matplotlib的一些技巧

http://www.yeolar.com/note/2011/04/28/matplotlib-tips/

# ------------------------------------------------------------  # 60個

import之用法	用前兩個就好
一、	讀一個套件
import numpy
y = numpy.sin(2*numpy.pi*t)

二、	讀一個套件、給個簡單的代號
import numpy as np

三、	單獨要某一個函數
from numpy import sin

四、	某個套件庫的函數全要
from numpy import *

#從0到10,很均勻的找出100個點。

x = np.linspace(0, 10, 100)

A = np.arange(10)
輸出:array([1, 2, …, 10])

>>> type(data)
<class 'str'>
>>> 
>>> type(a)
<class 'int'>

# ------------------------------------------------------------  # 60個

內置函數列表及方法：

Python中包括下面的列表函數功能：
SN 	函數及描述
1 	cmp(list1, list2)	比較兩個列表的元素
2 	len(list)		給出列表的總長度
3 	max(list)		從列表中，項目的最大值
4 	min(list)		從列表中，項目的最小值
5 	list(seq)		一個元組到列表的轉換

數據類型轉換：
函數 			描述
int(x [,base])		將x轉換為一個整數。基數指定為base，如果x是一個字符串。
long(x [,base] )	將x轉換為一個長整數。基數指定為base，如果x是一個字符串。
float(x)		將x轉換到一個浮點數。
complex(real [,imag])	創建一個複數。
str(x)			轉換對象x為字符串表示形式。
chr(x)			整數轉換為一個字符。
unichr(x)		整數轉換為一個Unicode字符。
hex(x)			將整數轉換為十六進製字符串。

內建轉換函式
str
int
float


int("1010", 2)
int("A0A0", 16)


Python包括以下執行數學計算的函數。
函數 		返回（描述）
abs(x)		x的絕對值：x和零之間的（正極）的距離。
ceil(x)		x的上限：最小整數不小於x
cmp(x, y)	-1 if x < y, 0 if x == y, 或1 if x > y
exp(x)		x的指數: ex
fabs(x) 	x的絕對值
floor(x) 	x的地板：最大的整數不大於x
log(x)		x的自然對數，對於x> 0時
log10(x) 	以10為底的對數，X>0。
max(x1, x2,...) 它最大的參數：值最接近正無窮大
min(x1, x2,...) 它的最小參數：值最接近負無窮大
modf(x) 	x的兩個項元組的整數和小數部分。這兩個元素具有相同的x符號。整數部分返回一個浮點數。
pow(x, y) 	x**y 的值
round(x [,n]) 	x在小數點四舍五入到n位數字。 Python遠離零點決定：round(0.5) 是1.0 而round(0.5) 為-1.0。
sqrt(x) 	x的平方根（x>0）

Random 模組
函數 		描述
choice(seq) 	從列表，元組或字符串隨機項。
randrange ([start,] stop [,step]) 	從範圍隨機選擇的元素（啟動，停止，步驟）
random() 	隨機產生一個介於0與1之間小數
seed([x]) 	設置生成隨機數使用整數開始值。調用任何其他隨機模塊函數之前調用這個函數。返回None。
shuffle(lst) 	隨機化代替列表中的項。返回None。
uniform(x, y) 	隨機浮點數r，使得x小於或等於r，r小於y

seed()				亂數產生器，以目前的系統時間為預設值
random()			亂數產生0~1之間的浮點數
choice(seq)			從序列項目中隨機挑選一個
randint(a, b)			從a到b之間產生隨機整數值
randrange(st, sp[, step])	在指定範圍內，依step遞增獲取一個隨機數
sample(polulation, k)		序列項目隨機挑選k個元素並以list回傳
shuffle(x[, random))		將序列項目重新洗排(shuffle)
uniform(a, b)			指定範圍內隨機生成一個浮點數

# ------------------------------------------------------------  # 60個

degrees(x) 	從弧度到度角 x 的轉換
radians(x) 	從角度到弧度角 x 的轉換

# ------------------------------------------------------------  # 60個

python特有的運算             

** 	指數冪- 執行運算符的指數（冪）計算 	a**b = 10 的 20 次冪
// 	Floor Division - Floor除法 - 操作數相除，其結果的小數點後的數字將被刪除。 	9//2 = 4 ， 9.0//2.0 = 4.0

指數
地板除

**=
//=

a = 0011 1100
b = 0000 1101

a&b = 0000 1100
a|b = 0011 1101
a^b = 0011 0001
~a  = 1100 0011

# ------------------------------------------------------------  # 60個
             
而中文的處理，我們可以透過unicode的編解碼來處理

!!!注意中文的檔案要加上# encoding: utf-8

單行註解為#,多行註解則用"""開頭與結尾
"""
這是一個簡單的python程式
介紹基本的語法
"""

Python - 十分鐘入門 
http://tech-marsw.logdown.com/blog/2014/09/03/getting-started-with-python-in-ten-minute

http://tech-marsw.logdown.com/blog/2016/01/10/crawler-index


python

使用matplotlib繪圖
http://me1237guy.pixnet.net/blog/post/64496047
http://me1237guy.pixnet.net/blog/post/64496047

https://matplotlib.org/index.html

https://matplotlib.org/gallery/index.html

https://matplotlib.org/api/cbook_api.html#matplotlib.cbook.get_sample_data

https://matplotlib.org/api/cbook_api.html#matplotlib.cbook.get_sample_data




https://matplotlib.org/gallery/lines_bars_and_markers/simple_plot.html#sphx-glr-gallery-lines-bars-and-markers-simple-plot-py



有关Matplotlib的一些技巧

http://www.yeolar.com/note/2011/04/28/matplotlib-tips/


matplotlib

https://medium.com/jameslearningnote/%E8%B3%87%E6%96%99%E5%88%86%E6%9E%90-%E6%A9%9F%E5%99%A8%E5%AD%B8%E7%BF%92-%E7%AC%AC2-5%E8%AC%9B-%E8%B3%87%E6%96%99%E8%A6%96%E8%A6%BA%E5%8C%96-matplotlib-seaborn-plotly-75cd353d6d3f



/**********************************************************
 * Filename	:	python_data.c
 * Description	:	python相關資料與片段程式
 **********************************************************/

測試有沒有裝tkinter
>>> import tkinter
>>> tkinter._test()
>>> 

[第 18 天] 資料視覺化 matplotlib
https://ithelp.ithome.com.tw/articles/10186484

tkinter教學
http://effbot.org/tkinterbook/
http://effbot.org/tkinterbook/tkinter-index.htm

python教學

https://sites.google.com/site/ezpythoncolorcourse/


http://www.runoob.com/python/python-tutorial.html
http://www.runoob.com/python/python-tutorial.html

http://tw.gitbook.net/python/index.html

C:\Users\user>python
Python 3.7.2 (tags/v3.7.2:9a3ffc0492, Dec 23 2018, 22:20:52) [MSC v.1916 32 bit (Intel)] on win32
Type "help", "copyright", "credits" or "license" for more information.
>>> import tkinter
>>> tkinter._test()
>>> tkinter._test()

各種python簡易說明

溝通網頁的利器 requests 模組

Sympy 這是 Python 用來繪製數學公式與進行符號運算的套件
requests：用於請求伺服器回傳資料，可用正則表達式篩選所需的資料。
BeautifulSoup：方便對特定的目標加以分析、擷取的強大模組。

Python的網頁解析套件 -- BeautifulSoup

# ------------------------------------------------------------  # 60個

Windows 7 安裝 Python @ kilo	2023/3/3 11:44下午

需要安裝Windows 7 Service Pack 1

KB2533623丁(Win7Win2008 R2)
windows6.1-kb976932-x86_c3516bc5c9e69fee6d9ac4f981f5b95977a8a2fa
windows6.1-kb2533552-x86_f2061d1c40b34f88efbe55adf6803d278aa67064

https://www.python.org/downloads/

官網下載最新版
python-3.11.2-amd64.exe

----------------pypy python test SP----------------

python待新增

python待尋找
python目前不會做的事情：
1. timer
2.
3.
4.

Python 與 OpenCV 基本讀取、顯示與儲存圖片教學
https://blog.gtwang.org/programming/opencv-basic-image-read-and-write-tutorial/

Python 使用 OpenCV、Dlib 實作即時人臉偵測程式教學
https://blog.gtwang.org/programming/python-opencv-dlib-face-detection-implementation-tutorial/

https://steam.oxxostudio.tw/category/python/ai/opencv.html
https://steam.oxxostudio.tw/category/python/ai/opencv-index.html

OpenCV播放影片

應該無法做到倒轉、快轉慢轉....

PIL有九种不同模式: 1，L，P，RGB，RGBA，CMYK，YCbCr，I，F。

1 : 为二值图像，非黑即白。每个像素用8个bit表示，0表示黑，255表示白。

L : 为灰度图像，每个像素用8个bit表示，0表示黑，255表示白，其他数字表示不同的灰度。
　　 转换公式：L = R * 299/1000 + G * 587/1000+ B * 114/1000。

----------------Python Reserved 暫存 候用 ST----------------

pySimpleGUI
turtle

turtle 海龜繪圖
https://docs.python.org/zh-cn/3/library/turtle.html

pySimpleGUI
https://github.com/PySimpleGUI/PySimpleGUI/tree/master/DemoPrograms

The PySimpleGUI Cookbook
https://www.pysimplegui.org/en/latest/cookbook/

DICOM in Python 
https://github.com/pydicom
https://pydicom.github.io/pydicom/dev/auto_examples/index.html
https://pydicom.github.io/pydicom/dev/old/pydicom_user_guide.html


----------------Python Reserved 暫存 候用 SP----------------

單底線 _ : 無名暫時變數
for _ in range(10):
	do_something()

抽象基礎類別
Abstract Base Class, ABC

# ------------------------------------------------------------  # 60個

整理下Python常用的GUI模块

1. tkinter
2. wxPython
3. PyQt / PySide
4. Kivy		用Python做手機App
5. DearPyGUI

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

輪廓矩(Moments)

Python+opencv+pyaudio实现带声音屏幕录制

轮廓提取模式mode: 不同的轮廓检测算法，常用的有RETR_EXTERNAL/RETR_LIST/RETR_CCOMP/RETR_TREE四种

method: 轮廓逼近方法，见，可使用更少的点表示轮廓，减少内存占用。

            //若無檔案，建立之
            if (!File.Exists("MainFile.txt")) File.WriteAllText("MainFile.txt", "");
            if (!File.Exists("Backup1.txt")) File.WriteAllText("Backup1.txt", "");
            if (!File.Exists("Backup2.txt")) File.WriteAllText("Backup2.txt", "");

            //將純文字檔全部讀出
            txtFile.Text = File.ReadAllText("MainFile.txt");
            txtBackup1.Text = File.ReadAllText("Backup1.txt");
            txtBackup2.Text = File.ReadAllText("Backup2.txt");
            //檔案移動
            File.Replace("MainFile.txt", "Backup1.txt", "Backup2.txt");

            // Write into the main file.
            ///寫入檔案
            File.WriteAllText("MainFile.txt", txtComment.Text);

# NG
ffmpeg -i kitano.mp4 -acodec pcm_s16le -f s16le -ac 1 -ar 16000 -f kitano.wav
ffmpeg -i kitano.mp4 -acodec pcm_s16le -f s16le -ac 1 -ar 16000 -f kitano.wav
ffmpeg -i kitano.mp4 -acodec pcm_s16le -f s16le -ac 1 -ar 16000 -f kitano.wav

# 這樣就可以了
ffmpeg -i kitano.mp4 kitano.wav
ffmpeg -i kitano.mp4 kitano.mp3

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

自動化
加時時偵測3個信號

MXXXXX HIGH @ 16:32.33

若未偵測，則其他timer來清掉???


# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個


W, H, D = 5, 4, 3
image = np.random.randint(0, 256, size=[H, W], dtype=np.uint8)  # np.random之randint不含尾

W, H, D = 5, 5, 3
image = np.zeros((H, W), dtype=np.uint8)




W = width
H = height
filename = "C:/_git//vcs/_4.python/opencv/data/_mask/mask1.png"
image = cv2.imread(filename, cv2.IMREAD_UNCHANGED)

image = cv2.resize(image, (W, H))  # 縮小尺寸，加快速度

while True:
    ret, frame = cap.read()  # 讀取影片的每一個影格
    if not ret:
        print("Cannot receive frame")
        break

    # 透過 for 迴圈合成影像
    for i in range(W):
        frame[:, i, 0] = frame[:, i, 0] * (1 - image[:, i, 3] / 255) + image[:, i, 0] * (image[:, i, 3] / 255)
        # frame[:, i, 1] = frame[:, i, 1] * (1 - image[:, i, 3] / 255) + image[:, i, 1] * (image[:, i, 3] / 255)
        # frame[:, i, 2] = frame[:, i, 2] * (1 - image[:, i, 3] / 255) + image[:, i, 2] * (image[:, i, 3] / 255)


                    r = Marshal.ReadByte(ptr, lineIndex + x + 2);
                    g = Marshal.ReadByte(ptr, lineIndex + x + 1);
                    b = Marshal.ReadByte(ptr, lineIndex + x);
                    Marshal.WriteByte(ptr, lineIndex + x + 2, (byte)(255 - r));
                    Marshal.WriteByte(ptr, lineIndex + x + 1, (byte)(255 - g));
                    Marshal.WriteByte(ptr, lineIndex + x, (byte)(255 - b));

return Marshal.ReadInt32(ptr) >= 0;
return Marshal.ReadInt32(ptr) >= 0;

Marshal.WriteInt32(new IntPtr(Ptr.ToInt64() + (typeof(MCvSeq), "flags").ToInt64()), 
Marshal.WriteInt32(new IntPtr(Ptr.ToInt64() + (typeof(MCvSeq), "flags").ToInt64()), 

devType = (Win32Wrapper.DBTDEVTYP)Marshal.ReadInt32(LParam, 4);
devType = (Win32Wrapper.DBTDEVTYP)Marshal.ReadInt32(LParam, 4);
devType = (Win32Wrapper.DBTDEVTYP)Marshal.ReadInt32(LParam, 4);

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個



要用 matplotlib 顯示圖片，要先透過 matplotlib.image 模組中的
imread() 方法讀取圖片，讀取後使用 imshow() 在圖表中繪製圖片，最後透過 plt.show() 顯示圖表。


# ------------------------------------------------------------  # 60個


函數 註解
help()
.__doc__


# ------------------------------------------------------------  # 60個


# plt存圖
# plt.imsave('tmp_image.png', image)



# ------------------------------------------------------------  # 60個

    imgname = (msg[0].split("/"))[-1]               # 使用-1是確定最右索引
    print(imgname)                                  # 輸出處理過程

# ------------------------------------------------------------  # 60個

fn = open('info.txt', 'r')
row = fn.readline()                                 # 讀取info.txt
while row:
    row = fn.readline()
fn.close()

# ------------------------------------------------------------  # 60個

    faces = face_cascade_classifier.detectMultiScale(
        img, scaleFactor=1.1, minNeighbors=3, minSize=(20, 20)
    )

imageCrop = img[y : y + h, x : x + w]  # 裁切
imageResize = cv2.resize(imageCrop, (160, 160))  # 重製大小

# ------------------------------------------------------------  # 60個

# np.allclose():檢查兩個數組是否每個元素都相似, 預設誤差在1e-05內

NumPy的实用函数整理之allclose

NumPy的实用函数整理之allclose
allclose()
NumPy函数allclose()用于匹配两个数组，输出为布尔值，默认在1e-05的误差范围内。如果两个数组中的项在容忍范围内不相等，则返回False。这是一种检查两个数组是否每个元素都相似的好方法。

allclose()
numpy.allclose(a, b, rtol=1.e-5, atol=1.e-8, equal_nan=False)

array1 = np.array([0.12,0.17,0.24,0.29])
array2 = np.array([0.13,0.19,0.26,0.31])

np.allclose(array1,array2,0.1)
# False

#把array1中的0.17改成0.18
array3 = np.array([0.12,0.18,0.24,0.29])

np.allclose(array3,array2,0.1)
# True


# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

save_name = "{}.abc".format(filename)

# ------------------------------------------------------------  # 60個
執行cmd命令的語法

    suf = abc_file.rstrip('.abc')
    cmd = "abc2midi {} -o {}".format(abc_file, suf + ".mid")
    print(cmd)
    os.system(cmd)
    cmd = "timidity {}.mid -Ow {}.wav".format(suf, suf)
    print(cmd)
    return os.system(cmd) 

# ------------------------------------------------------------  # 60個

log : true/false

plt.xlabel('Episodes (log scale)' if log else 'Episodes')

# ------------------------------------------------------------  # 60個

"""
video_filename = "C:/_git/vcs/_1.data/______test_files1/_video/spiderman.mp4"
#video_filename = "D:/內視鏡影片/_ims影片2/180824-1025.mp4"

cap = cv2.VideoCapture(video_filename)
# cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    frame = process(frame)
    cv2.imshow("frame", frame)
    k = cv2.waitKey(1)
    if k == ESC:
        break

cap.release()
cv2.destroyAllWindows()
"""




"""
兩圖 alpha 疊合
cv2.addWeighted(overlay, 0.1, draw, 1 - 0.1, 0, draw)
"""

# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

num=1234
bin(num)	轉二進位
hex(num)	轉十六0x15 :  : 最大水平圖形尺寸 (單位為公分)。
進位

可以直接寫 
0xffff		十六進位
0b1010_1010	二進位

print:
用%參數格式化輸出
format函數格式化輸出

基本內建函數
bin()
hex()
str()
int()
len()
max()
min()
# ------------------------------------------------------------  # 60個

時間模組

time()
sleep(n)
asctime()
ctime()
localtime()
clock()
process_time()

plot	折線
scatter	散點
bar	長條
hist	直方
pie	圓餅

座標軸設定函數：
title
axis
xlim/ylim
label
xlabel/ylabel
xticks/yticks
tick_params	設定座標軸的刻度大小、顏色
legend
text
grid
show
cla()		清除圖表

linspace(ST, SP, N)
arange(ST, SP, STEP)	array range

fill_between()	填滿區間

標記符號
plt.plot(..., "rx")
plt.plot(..., "g.")
plt.plot(..., "b^")

plt.legend(("Orange", "Lemons"), loc="upper right")


# 樣本點的形狀
markers = ["x", "o", "^"]
plt.scatter(X_0, X_1, marker=markers[k], s=50)
plt.scatter(X_0, X_1, marker="s", s=200, alpha=0.5)

colors = {0: "red", 1: "blue", 2: "y"}
group.plot(ax=ax, kind="scatter", x="x", y="y", label=key, color=colors[key])


詞雲直接存圖

if A in B:

string.replace('A', 'B')

python shell (IDLE)快捷鍵
可以在option>configure IDLE>keys更改

自動完成 Tab
上一歷史輸入(history-previous) alt+p
下一歷史輸入(history-next)alt+n
打開自動完成選擇 ctrl+space
查看class alt+c
中斷執行 ctrl+c
尋找選取 ctrl+F3
縮排ctrl+[ / ]
顯示呼叫提示 ctrl+\
註解/取消註解 選取範圍 alt+3/ 4
顯示區段(ex: []or()的範圍)

IDLE常用快捷键

打开IDLE，Option → Configure IDLE → Keys，查看快捷方式

快捷键	说明	适用于
F1	打开Python帮助文档	Python文件窗口和Shell窗口均可适用
Alt+P	浏览历史命令（上一条）	仅Python Shell窗口可用
Alt+N	浏览历史命令（下一条）	仅PythonShell窗口可用
Alt+/	自动补全前面曾经出现过的单词，如果之前有多个单词具有相同前缀，可以连续按下快捷键，在多个单词中循环选择	Python文件窗口和Shell窗口均可用
Alt+3	注释代码块	仅Python文件窗口可用
Alt+4	取消注释代码块	仅Python文件窗口可用
Alt+g	转到某一行	仅Python文件窗口可用
Ctrl+Z	撤销一步操作	Python文件窗口和Shell窗口均可用
Ctrl+Shift+Z	恢复上一次的撤销操作	Python文件窗口和Shell窗口均可用
Ctrl+S	保存文件	Python文件窗口和Shell窗口均可用
Ctrl+]	缩进代码块	仅Python文件窗口可用
Ctrl+[	取消缩进代码块	仅Python文件窗口可用
Ctrl+F6	重新启动Python Shell	仅Python文件窗口可用
————————————————


IDLE 編輯狀態時：
Ctrl+[、Ctrl+] 	縮排程式碼（可選取多行）
Alt+3、Alt+4 	註釋、取消註釋程式碼行（可選取多行）
Alt+5、Alt+6 	設定 Tab 鍵等於幾個空白格
Alt+/ 	單詞完成,只要文中出現過,就可以幫你自動補齊。多按幾次可以迴圈選擇
Alt+M 	開啟模組程式碼,先選中模組,然後按下此快捷鍵,會幫你開啟改模組的py原始碼供瀏覽
Alt+F+P 	開啟路徑瀏覽器,方便選擇匯入包進行檢視瀏覽
Tab 	輸入時按 Tab，會出現選單供選擇；輸入物件. 後按 Tab，會出現 method 選單供選擇；選取多行，可以一次縮排多行

封包（套件）
封包就是存放著模組的資料夾，這時候就有個問題了，任何的程式碼都一定會被放在資料夾中，那到底是怎麼樣的資料夾才能叫做封包呢？關鍵在於那個資料夾中有沒有名為**init.py**的這支檔案，這隻檔案里不用寫任何內容，只要資料夾裡面有這隻檔案，那麼python就會認為這個資料夾是個封包
-- 專案資料夾 -- 主程式.py -- 封包資料夾 -- __init__.py #有這支檔案的資料夾 就是封包 -- 模組1.py -- 模組2.py
接著要使用封包裡的模組

#使用封包
import 封包名稱.模組名稱
import 封包名稱.模組名稱 as 模組別名


Package
Package 則是將一群 Module 的集合，使用特別的方法將數個 Module 封裝起來:

# ------------------------------------------------------------  # 60個

目前
cv2.imshow('image',image)
還不能顯示多圖

opencv的應該盡量用 matplotlib顯示
這樣才可以多個功能畫在一起    好像有問題


vcs random color

Random rand = new Random();

Color.FromArgb(rand.Next(256), rand.Next(256), rand.Next(256))








# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個


URL = "https://movies.yahoo.com.tw/movie_intheaters.html/?page={0}"

ua = UserAgent()
headers = {"user-agent": ua.random}

all_movies = [["中文片名", "英文片名", "期待度", "海報圖片", "上映日"]]
for page in range(1, 11):
    url = URL.format(page)
    print(url)


from fake_useragent import UserAgent

URL = "https://movies.yahoo.com.tw/movie_intheaters.html/?page={0}"

ua = UserAgent()
headers = {"user-agent": ua.random}
r = requests.get(url, headers=headers)
if r.status_code == requests.codes.ok:
    soup = BeautifulSoup(r.text, "lxml")
    print(soup.prettify())  # 把排版後的 html 印出來


with open("movies.csv", "w+", newline="", encoding="utf-8") as fp:
    writer = csv.writer(fp)
    for item in all_movies:
        writer.writerow(item)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

from fake_useragent import UserAgent

url = "https://movies.yahoo.com.tw/movie_intheaters.html/?page=1"
ua = UserAgent()
headers = {"user-agent": ua.random}

all_movies = [["中文片名", "英文片名", "期待度", "海報圖片", "上映日"]]
page = 1
while True:
    print("抓取: 第" + str(page) + "頁 網路資料中...")
    page = page + 1
    r = requests.get(url, headers=headers)
    if r.status_code == requests.codes.ok:
        soup = BeautifulSoup(r.text, "lxml")
        
with open("movies2.csv", "w+", newline="", encoding="utf-8") as fp:
    writer = csv.writer(fp)
    for item in all_movies:
        writer.writerow(item)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# 要用到 google sheet的
def auth_gss_client(path, scopes):  # 建立憑證
    credentials = ServiceAccountCredentials.from_json_keyfile_name(path, scopes)
    return gspread.authorize(credentials)

import gspread
from oauth2client.service_account import ServiceAccountCredentials
from time import sleep

auth_json_path = "D:/_git/vcs/_1.data/______test_files1/_key/PythonUpload.json"
gss_scopes = ["https://spreadsheets.google.com/feeds"]
gss_client = auth_gss_client(auth_json_path, gss_scopes)  # 連線

spreadsheet_key = "您自己的key"
sheet = gss_client.open_by_key(spreadsheet_key).sheet1  # 開啟工作表
sheet.clear()  # 清除工作表內容


    """ skip
    # 儲存 Google 試算表
    print("資料寫入雲端 Google 試算表中，請等侯幾分鐘!")
    listtitle = ["分類", "書名", "圖片網址", "作者", "出版社", "出版日期", "優惠價", "內容"]
    sheet.append_row(listtitle)  # 標題
    for item1 in list1:  # 資料
        sheet.append_row(item1)
        sleep(1)  # 必須加上適當的 delay
    """
# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# randrange 過期
    r = random.randrange(0, 256)  # 不含尾
    g = random.randrange(0, 256)  # 不含尾
    b = random.randrange(0, 256)  # 不含尾

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("sending %s = %s", metric_name, metric_value)



logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("sending %s = %s", metric_name, metric_value)



import logging

# Display progress logs on stdout
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

import logging

logging.basicConfig()
logger = logging.getLogger(__name__)



logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)




logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)



        logger.info(
            "Call: %s.__get__(%r, %r)",
            self.__class__.__name__,
            instance,
            owner,
        )

import logging

logger = logging.getLogger(__name__)


        logger.debug("%s getting %s", self.__class__.__name__, item)
        logger.info("Index %d: %s", index, result)


        logger.debug(
            "%s Producing next value: %r", self.__class__.__name__, value
        )

    logger.info(
        "\n\tEven records: %s\n\t Odd records: %s", show(even), show(odd)
    )

"""
HERE = os.path.abspath(os.getcwd())
print(HERE)
DEST_DIR = os.path.abspath(os.path.join(HERE, os.pardir, "openssl"))
print(DEST_DIR)
"""
# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

from . import aliases
from . import context # 引入同層資料夾的 context.py
from . import process # 引入同層資料夾的 process.py
from . import ABuTradeProxy # 引入同層資料夾的 ABuTradeProxy.py
from .ABuBenchmark import AbuBenchmark # 從同層資料夾的 ABuBenchmark.py 引入 AbuBenchmark物件
from .ABuMLFeature import AbuFeatureDegExtend # 從同層資料夾的 ABuMLFeature.py 引入 AbuFeatureDegExtend物件

從上一層資料夾的XXX資料夾的YYY檔案 引入ZZZ
from ..CoreBu import ABuEnv
from ..CoreBu.ABuEnv import EMarketTargetType
from ..MarketBu.ABuSymbolFutures import AbuFuturesCn, AbuFuturesGB
from ..MarketBu.ABuHkUnit import AbuHkUnit
from ..MarketBu import ABuMarket
from ..MarketBu.ABuMarket import MarketMixin

# 從 上一層資料夾CoreBu裡面ABuEnv.py 引入函數xxxx
from ..CoreBu.ABuEnv import EMarketDataSplitMode, EMarketTargetType
# 從 上一層資料夾MarketBu 引入函數xxxx
from ..MarketBu import ABuSymbolPd
# 從 上一層資料夾MarketBu裡面ABuSymbol.py 引入函數xxxx
from ..MarketBu.ABuSymbol import IndexSymbol, Symbol

# Dummy file to make this directory a package.



"""Entry point to the ``statusweb`` package."""

from os import path

static_folder = path.join(path.dirname(__file__), "static")

here = os.path.dirname(__file__) or os.curdir

pkg_dir = os.path.dirname(__file__)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

import datetime
import logging

utc_timestamp = (
    datetime.datetime.utcnow().replace(tzinfo=datetime.timezone.utc).isoformat()
)

logging.info("start")
logging.info("aaaaaaaaaaa")
logging.info("Python timer trigger function 執行時間： %s", utc_timestamp)

# ------------------------------------------------------------  # 60個

import logging

logger = logging.getLogger(__name__)
logger.warning('Unable to symlink %r to %r', src, dst)
logger.warning('unable to copy script %r, ''may be binary: %s', srcfile, e)

import os

print(os.name)


# 在 os 模組下還有另一個 uname() 函式可以使用，uname() 會回傳作業系統相關的版本資訊，

import os

# print(os.uname())

import sys

print(sys.platform)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# pandas忽略赋值警告
pd.options.mode.chained_assignment = None

# numpy，pandas显示控制，默认开启
# pandas DataFrame表格最大显示行数
pd.options.display.max_rows = 20
# pandas DataFrame表格最大显示列数
pd.options.display.max_columns = 20
# pandas精度浮点数显示4位
pd.options.display.precision = 4
# numpy精度浮点数显示4位，不使用科学计数法
np.set_printoptions(precision=4, suppress=True)


# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個


3. platfrom — 获取底层平台的标识数据

Python 官网介绍: platform — Access to underlying platform’s identifying data

platfrom模块的部分函数和属性:

platform.platform()                 # 平台信息, 如: "Darwin-18.2.0-x86_64-i386-64bit"

platform.system()                   # 系统名称, 如: "Linux", "Darwin", "Java", "Windows"
platform.node()                     # 计算机的网络中名称
platform.release()                  # 系统的版本, 如: "18.2.0"
platform.version()                  # 系统的发行版本, 如: "Darwin Kernel Version 18.2.0: ***"
platform.machine()                  # 机器类型, 如: "arm64"、"AMD64"、"x86_64"、"i386"
platform.processor()                # 真实处理器名称, 如: "arm"、"i386"

platform.uname()                    # 一个元祖, 包含了 6 个属性: 
                                    # uname_result(system='Darwin', 
                                    #              node='******', 
                                    #              release='21.0.1', 
                                    #              version='Darwin Kernel ... /RELEASE_ARM64_T6000', 
                                    #              machine='x86_64',
                                    #              processor='arm64')

platform.python_build()             # 内部版本号和日期, 一个元祖: (buildno, builddate)
platform.python_compiler()          # 编译 Python 的编译器, 如: "Clang 6.0 (clang-600.0.57)"
platform.python_branch()            # 标识 Python 实现 SCM 分支的字符串
platform.python_implementation()    # Python 实现, 如: "CPython"、"IronPython"、"Jython"、"PyPy"
platform.python_revision()          # 标识 Python 实现 SCM 修订版的字符串
platform.python_version()           # Python 版本, 格式为: "major.minor.patchlevel", 如: "3.7.3"


Python sys.platform
Python 判斷 OS 作業系統的方法可以使用 sys.platform，sys.platform 回傳的結果有 aix、linux、win32、cygwin、darwin 這幾種，

Windows10/Ubuntu16.04/MacOS10.15.7
win32/linux/darwin

sys.platform 回傳的種類情況分為這幾種，
系統種類 	回傳值
AIX 		'aix'
Linux 		'linux'
Windows 	'win32'
Windows/Cygwin 	'cygwin'
macOS 		'darwin'

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# 第一步：閾值化，生成二值圖
# 圖像平滑

dst = cv2.GaussianBlur(image1, (3, 3), 0.5)  # 執行高斯模糊化
# Otsu 閾值分割
OtsuThresh = 0
OtsuThresh, dst = cv2.threshold(dst, OtsuThresh, 255, cv2.THRESH_OTSU)

# 形態學開運算(消除細小白點)
# 創建結構元
s = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
dst = cv2.morphologyEx(dst, cv2.MORPH_OPEN, s, iterations=2)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

height = 3  # 矩陣高度
width = 5  # 矩陣寬度

image = np.random.randint(2, size=(height, width))  # 建立0, 1矩陣
print(f"矩陣內容 = \n{image}")

nonzero_img = np.nonzero(image)  # 獲得非0元素座標
print(f"非0元素的座標 \n{nonzero_img}")

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

height = 3  # 矩陣高度
width = 5  # 矩陣寬度
image = np.random.randint(2, size=(height, width))  # 建立0, 1矩陣
print(f"矩陣內容 = \n{image}")
nonzero_img = np.nonzero(image)  # 獲得非0元素座標
loc_img = np.transpose(nonzero_img)  # 執行矩陣轉置
print(f"非0元素的座標 \n{loc_img}")

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

height = 3  # 矩陣高度
width = 5  # 矩陣寬度

image = np.random.randint(2, size=(height, width))  # 建立0, 1矩陣
print(f"矩陣內容 = \n{image}")

loc_img = cv2.findNonZero(image)  # 獲得非0元素座標
print(f"非0元素的座標 \n{loc_img}")

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

像 __doc__ 這樣前後都有雙底線的名稱，
在 Python 叫做 魔術方法（Magic Methods） 或 雙底線方法（Dunder Methods，Double Underscore 的縮寫）

1. 常見特殊屬性
• __name__：模組或函式的名稱。
• __dict__：儲存物件或模組屬性的字典（例如 obj.__dict__）。
• __file__：模組所在的檔案路徑。
• __class__：物件所屬的類別。

2. 常見類別魔術方法（控制物件行為）

• __init__：建立新物件時的初始化方法（建構式）。
• __str__：定義使用 print() 或 str() 印出物件時顯示的友善字串。
• __repr__：定義開發除錯或互動模式下看到的官方字串表示。
• __len__：讓自訂物件支援 len(obj)。
• __call__：讓物件可以像函式一樣被呼叫 obj()。

3. 運算子重載方法

• __add__：定義 + 運算子的行為。
• __eq__：定義 == 相等比較的行為。
• __getitem__ / __setitem__：定義中括號取值與賦值（如 obj[key]）。

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個




    def print_label(filename, func):
        name = re.split(r'[-.]', filename)[0]
        sys.stdout.write(
            ("[%s] %s... "
                % (name.center(7), func.__doc__.strip())
            ).ljust(52))
        sys.stdout.flush()



    def print_results(size, n, real, cpu):
        bw = n * float(size) / 1024 ** 2 / real
        bw = ("%4d MB/s" if bw > 100 else "%.3g MB/s") % bw
        sys.stdout.write(bw.rjust(12) + "\n")
        if cpu < 0.90 * real:
            sys.stdout.write("   warning: test above used only %d%% CPU, "
                "result may be flawed!\n" % (100.0 * cpu / real))

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個




hist_b = cv2.calcHist([image0], [0], None, [256], [0, 256])
hist_g = cv2.calcHist([image0], [1], None, [256], [0, 256])
hist_r = cv2.calcHist([image0], [2], None, [256], [0, 256])
cc = np.concatenate((hist_r, hist_g, hist_b))


import random

def get_random_name():
    characters = "abcdefghijklmnopqrstuvwxyz0123456789_"
    characters = "ABCDEFG"
    r = random.Random()
    letters = [r.choice(characters) for dummy in range(4)]
    return ''.join(letters)

for _ in range(5):
    name = get_random_name()
    print(name)


import os
cur_pid = os.getpid()
print('cur_pid = ', cur_pid)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

filename = "aaaa.csv"
with open(filename, "w", encoding="utf-8", newline="") as fp:
    writer = csv.writer(fp)
    writer.writerow(columns[1:5])
    writer.writerows(data)
print("存檔檔案 :", filename)


    filename = "tmp_教育部統計處資料2_" + os.path.basename(url.format(year))
    print("存檔檔案 :", filename)
    with open(filename, "w", encoding="utf-8", newline="") as fp:
        writer = csv.writer(fp)
        writer.writerow(columns[1:5])
        writer.writerows(data)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

程式內不能用 \　Backslash (反斜線)
在 檔案路徑, 要改用 \\ 或 /
在註解內 black會報錯

vcs抓打鼓節奏

opencv目前像是不能做到動畫功能
例如

gamma 由 0:0.01:1 變化

圖片連續顯示之

# ------------------------------------------------------------  # 60個

"""
HSV簡單介紹分別為：
色相(H)：色彩的顏色名稱，如紅色、黃色等。
飽和度(S)：色彩的純度，越高色彩越純，低則逐漸變灰，數值為0-100%。
明度(V)：亮度，數值為0-100%。
"""

# ------------------------------------------------------------  # 60個

class Book:
    #定義方法一：取得書籍名稱和價格
    def setInfo(self, title, price):
        self.title = title
        self.price = price
    #定義方法二：輸出書籍名稱和價格
    def showInfo(self):
        print('書籍名稱:{0:6s}, 價格:{1:4s}元'.format(
            self.title, self.price))
# 產生物件
book1=Book()#物件1
book1.setInfo('Python一週速成', '360')
book1.showInfo() #呼叫方法
book2=Book()#物件2
book2.setInfo('網路行銷與社群行銷', '520')
book2.showInfo()

# ------------------------------------------------------------  # 60個

class Date:
    def setDate(self,birthday): #第一種方法
        self.birthday =birthday
    def showDate(self): #第二種方法
        print("出生年月日:",self.birthday)
d1 = Date()#第一個物件
d1.setDate("民國67年7月3日")#呼叫方法時傳入字串
d1.showDate()
d2 = Date()#第二個物件
d2.setDate([67,7,3])#呼叫方法時傳入串列

# ------------------------------------------------------------  # 60個

"""
    函數功能：計算獎金的百分比
    price:產品單價
    num:銷售數量
    price*num:銷售業績總額
    total:實得獎金
"""
def payment():
    price = float(input("產品單價："))
    num = float(input("銷售數量："))
    rate = 0.35  #抽取獎金的百分比
    total = price * num * rate
    return price*num, total

"""
import my_module #匯入自己建立的模組
e1 ,e2 = my_module.payment()  #呼叫自訂模組內的函數
print("總銷售業績{},應付獎金：{}".format(e1, e2))
"""
# ------------------------------------------------------------  # 60個

----------------一句話說明python模組 ST----------------

pickle Python 物件序列化

Selenium	瀏覽器自動化操作
PyAutoGUI	鍵盤滑鼠自動化
gradio		神奇網頁互動介面
schedule	定時執行任務
tqdm		進度條
cnlunardate	農曆日期

開放原碼專案名稱	簡述
TensorFlow		人工智慧框架 : Google的 機器學習框架
PyTorch			人工智慧框架 : 臉書的 機器學習框架
CNTK			人工智慧框架 : 微軟的 機器學習框架
OpenCV			電腦視覺工具
Keras			機器學習函式庫
Stable Diffusion	文字轉圖像的擴散模型
DeepFaceLab		比DeepFaake更強大的AI偽造技術
Theano			函式庫與最佳化編譯器
YOLOv7			即時物件偵測模型

----------------一句話說明python模組 SP----------------


----------------Colab ST----------------

"""
# 選取檔案的寫法
from google.colab import files
uploaded = files.upload()
print(uploaded)
"""

print('aaa')
cc = os.listdir("/content/drive/My Drive/Colab Notebooks")
print(cc)

print('bbb')

df = pd.read_csv("/content/drive/MyDrive/CSV/iris_sample.csv")
cc = df.head()
print(cc)

print('ccc')

import matplotlib
import matplotlib.font_manager as fm
!wget -O MicrosoftJhengHei.ttf https://github.com/a7532ariel/ms-web/raw/master/Microsoft-JhengHei.ttf
!wget -O ArialUnicodeMS.ttf https://github.com/texttechnologylab/DHd2019BoA/raw/master/fonts/Arial%20Unicode%20MS.TTF
 
fm.fontManager.addfont('MicrosoftJhengHei.ttf')
matplotlib.rc('font', family='Microsoft Jheng Hei')
 
fm.fontManager.addfont('ArialUnicodeMS.ttf')
matplotlib.rc('font', family='Arial Unicode MS')

# ------------------------------------------------------------  # 60個
# colab
# ------------------------------------------------------------  # 60個

"""
os.chdir("/content/")
"""

from google.colab import drive
drive.mount("/content/drive")
# drive.mount("/content/drive", force_remount=True)

os.chdir("/content/drive/MyDrive/data/ch08")  # 使用 Colab 要換路徑使用，本機環境可以刪除
filenames = os.listdir()  # 轉出一層, 指定目錄, 若無參數, 就是當前目錄
print("4轉出一層(資料夾+檔案)\n", filenames)
print("當前目錄下共有 :", len(filenames), "個項目(資料夾+檔案)")

if os.path.isfile("img3.jpg"):
  print('有')
else:
  print('無')

if os.path.isfile("/content/yolo.h5"):
  print('有')
else:
  print('無')

# ------------------------------------------------------------  # 60個

colab執行Shell命令 !
!pip install pytube
!pip list
!pwd
!ls

魔術指令 %
%lsmagic	顯示所有可用的魔術指令
#cd
## writefile filename 寫檔
#run filename
 
jupyter 命令
!cat /proc/cpuinfo
!bash


import os
from google.colab import drive
drive.mount("/content/drive")

# 此時在目錄/content/drive下
filenames = os.listdir()  # 轉出一層, 指定目錄, 若無參數, 就是當前目錄
print("1轉出一層(資料夾+檔案)\n", filenames)
print("當前目錄下共有 :", len(filenames), "個項目(資料夾+檔案)")

# 至我的雲端硬碟根目錄MyDrive
os.chdir("/content/drive/MyDrive")  # 使用 Colab 要換路徑使用，本機環境可以刪除
filenames = os.listdir()  # 轉出一層, 指定目錄, 若無參數, 就是當前目錄
print("2轉出一層(資料夾+檔案)\n", filenames)
print("當前目錄下共有 :", len(filenames), "個項目(資料夾+檔案)")

os.chdir("/content/drive/MyDrive/Colab Notebooks")  # 使用 Colab 要換路徑使用，本機環境可以刪除
filenames = os.listdir()  # 轉出一層, 指定目錄, 若無參數, 就是當前目錄
print("3轉出一層(資料夾+檔案)\n", filenames)
print("當前目錄下共有 :", len(filenames), "個項目(資料夾+檔案)")

os.chdir("/content/drive/MyDrive/CSV")  # 使用 Colab 要換路徑使用，本機環境可以刪除
filenames = os.listdir()  # 轉出一層, 指定目錄, 若無參數, 就是當前目錄
print("4轉出一層(資料夾+檔案)\n", filenames)
print("當前目錄下共有 :", len(filenames), "個項目(資料夾+檔案)")



colab通用之

一開始的ls

寫檔案是寫在哪裡? 會永久留存嗎?



檔案/在GitHub中儲存副本 / 或使用colab編輯GitHub上的檔案，按儲存

存放區
bunshue/vcs

檔案路徑
_4.python/ipynb/ddd0529.ipynb

記得打勾加入Colab連結

------------------------------
編輯/筆記本設定/選GPU
------------------------------

"""
GPU
1.安裝: pip install nvidia-ml-py3
2.#常用的指令：
import pynvml
pynvml.nvmlInit()
# 這裏的0是GPU id
handle = pynvml.nvmlDeviceGetHandleByIndex(0)
meminfo = pynvml.nvmlDeviceGetMemoryInfo(handle)
print(meminfo.used)
3. 指令參考網址:https://docs.nvidia.com/deploy/nvml-api/group__nvmlDeviceQueries.html#group__nvmlDeviceQueries
"""

# ------------------------------------------------------------  # 60個

#!cp  /content/db.sqlite3          "/content/drive/MyDrive/Colab Notebooks/package/tchinese_db.sqlite3"
#!cp "/content/drive/MyDrive/Colab Notebooks/package/tchinese_db.sqlite3" /content/db.sqlite3

# ------------------------------------------------------------  # 60個

#Colab資料夾設定方法
!pip install google.colab 
!pip install google.colab
!pip install google.colab

"""
!mkdir -p /drive
#umount /drive
!mount --bind /content/drive/My\ Drive /drive
!mkdir -p /drive/ngrok-ssh
!mkdir -p ~/.ssh


!mkdir -p /drive/ngrok-ssh
%cd /drive/ngrok-ssh
!wget https://bin.equinox.io/c/4VmDzA7iaHb/ngrok-stable-linux-amd64.zip -O ngrok-stable-linux-amd64.zip
!unzip -u ngrok-stable-linux-amd64.zip
!cp /drive/ngrok-ssh/ngrok /ngrok
!chmod +x /ngrok
"""

# ------------------------------------------------------------  # 60個

"""
!mkdir -p /drive
!mount --bind /content/drive/My\ Drive /drive
!mkdir -p /drive/ngrok-ssh
!mkdir -p ~/.ssh

# ------------------------------------------------------------  # 60個

!mkdir -p /drive/ngrok-ssh
%cd /drive/ngrok-ssh
!wget https://bin.equinox.io/c/4VmDzA7iaHb/ngrok-stable-linux-amd64.zip -O ngrok-stable-linux-amd64.zip
!unzip -u ngrok-stable-linux-amd64.zip
!cp /drive/ngrok-ssh/ngrok /ngrok
!chmod +x /ngrok
"""

# ------------------------------------------------------------  # 60個

----------------Colab SP----------------

python 之 ''' 與  ''' 內, 不可以存在 \

程式內不允許有 \ 反切


在tk內顯示opencv

np.meshgrid為numpy之函數

用scatter 用3d表示之


唐三藏 Tang
孫悟空 Monkey
豬八戒 Pig
沙悟淨 Sand
白龍馬 Horse

二郎神
千里眼 Eye
順風耳 Ear

牛魔王 Ox
紅孩兒 Child
白骨精 Bone
蜘蛛精 Spider


還是應該要有一個vcs螢幕截圖的常駐程式  隨時要用 例如 看yt時


[, , , , , 
, , 87, 98, 97, 87, 79, 74, 79, 82, 79, 73, 87, 90, 71, 82, 92, 92, 86, 94, 85
, 94, 76, 87, 75, , 89, 85, 82, 87, 88, 78, 94, 93, 92, 87, 72, 95, 99, 83, 89, 85
, 93, 90, 72, 91, 75, 97, 77, 84, 94, 98, 71, 80, 87, 93, 77, 93, 83, 85, 99, 79, 79, 82, 78, 71
, 91, 82, 74, 78, 83, 90, 75, 76, 96, 94, 81, 74, 96, 73, 84, 72, 99, 97, 95, 87, 89, 99, 75, 88



Python的應用領域

目前Python在Web應用開發、雲基礎設施、DevOps、網絡爬蟲開發、數據分析挖掘、機器學習等領域都有著廣泛的應用，因此也產生了Web後端開發、數據接口開發、自動化運維、自動化測試、科學計算和可視化、數據分析、量化交易、機器人開發、圖像識別和處理等一系列的職位。


OK
《Python Cookbook in Chinese》 3rd Edition 翻译

《Python Cookbook》3rd 中文版3.0.0正式发布

在线阅读地址：http://python3-cookbook.readthedocs.org/zh_CN/latest/

最新版(3.0.0)下载

    中文简体版PDF下载地址：https://pan.baidu.com/s/1pL1cI9d
    中文繁体版PDF下载地址：https://pan.baidu.com/s/1qX97VJI



《Python 神乎其技》免費教學文章整理
https://haosquare.com/python-tricks/



python
https://pythonziliao.com/post/826.html


MediaPipe 解決方案指南
https://ai.google.dev/edge/mediapipe/solutions/guide?hl=zh-tw


安裝MediaPipe執行環境
https://sites.google.com/view/zsgititit/home/ji-qi-xue-xi/%E5%AE%89%E8%A3%9Dmediapipe%E5%9F%B7%E8%A1%8C%E7%92%B0%E5%A2%83

使用 MediaPipe ( 舊版 )
https://steam.oxxostudio.tw/category/python/ai/ai-mediapipe.html#google_vignette

Python的串口使用，自
https://fantasyhh.github.io/2019/08/01/Arduino-Serial/


Matplotlib 立體圖
https://openhome.cc/Gossip/DCHardWay/Axes3D.html


matplotlib的二维作图及三维作图 ax.plot_wireframe， scatter
https://www.cnblogs.com/tangjunjun/articles/10854423.html


標準化py文件

ABC.txt
poem.txt
article.txt
big5 gb2312... formats
	animals.csv

MyDictionary

csv檔 => 字典 = > 資料庫

資料庫 增查改刪

CRUD 增查改刪

CRUD (新增:Create , 讀取:Read, 更新: Update, 刪除:Delete)
增	新增:Create	POST
查	讀取:Read	GET
改	更新:Update	PUT
刪	刪除:Delete

CRUD 增查改刪
增加（Create，意為「建立」）
查詢（Read，意為「讀取」）
改正（Update，意為「更新」）
刪除（Delete）


莫煩 python
https://mofanpy.com/

https://github.com/MorvanZhou

turtle 指令
turtle.Screen().reset()

# ------------------------------------------------------------  # 60個

做一個完整版 TextEditor 大整理

# ------------------------------------------------------------  # 60個

CVzone

OpenCV是一个开源计算机视觉库，可提供播放不同图像和视频流的权限，还有助于端到端项目，如对象检测、人脸检测、对象跟踪等。

CVzone是一个计算机视觉包，可以让我们轻松运行像人脸检测、手部跟踪、姿势估计等，以及图像处理和其他 AI 功能。
它的核心是使用 OpenCV 和 MediaPipe 库。请点击此处获取更多信息。

https://github.com/cvzone/cvzone

AttributeError: module 'PIL.Image' has no attribute 'ANTIALIAS'

Pillow 10.0.0後 將
Image.ANTIALIAS
刪除

改成
Image.LANCZOS
Image.Resampling.LANCZOS


python data


pypy
找出指定目錄下所有 空 資料夾
找出指定目錄下所有 空 檔案


檔案整理要考慮是否要搬含資料夾
像是s94的 不用看資料夾
有些也不用考慮 例如xxxx 因為資料夾名會和檔案名一樣
只需要改短檔名即可

fx內也可以建立fx

Dictionaries Set List Tuple

random模組的方法
seed()
random()	產生0~1之間的浮點數
choice(seq)	從串列中隨機挑一個
randint(a, b)	從a~b中產生一個整數亂數
randrange(st, sp [, step])	從st~sp中產生一個step遞增的亂數
sample(polulation, k) 隨機挑選k個元素並以串列回傳
shuffle() 將串列資料洗牌
uniform(a, b) 從a~b中 隨機生成一個浮點數



內建函式 進位轉換 進位轉換之函數
bin(int)	十進位 轉 二進位
oct(int)	十進位 轉 八進位
hex(int)	十進位 轉 16進位
int(s, base)	字串s根據base轉成十進位
int(s, base)	字串根據基底轉成十進位

數學模組
math之屬性與方法
pi
e
ceil(x)
floor(x)
exp(x)
sqrt(x)
pow(x, y)	x ^ y
fmod(x, y)	x % y
hypot(x, y)	sqrt(x^2+y^2)
gcd(x, y)	GCD
isnan(x, y)	是否NaN
isinf(x, y)	是否inf

ord() 查詢某個字元的ASCII值
chr() 將ASCII的值轉換成英文字母

PySimpleGUI	建立應用程式的函示庫

PySimpleGUI的零件一欄表
Text		文字
Input		輸入欄位
Button		按鈕
Multiline	多行文字
FileBrowse	選取檔案按鈕
FolderBrowse	選取資料夾按鈕

# ------------------------------------------------------------  # 60個

Python資料型態
數值(Number)	-- 整數(Integers, int) 和 浮點數(Floats, float)
字串(String)
布林(Boolean)

字典(Dictionary){}
集合(Set){}
串列(List)[]
元組(Tuple)()
後四者為容器型態(container type)

新進文件要如何整理?

Python字串 不允許變更內容

使用豆瓣源 安裝moviepy	ok in kilo	2024/1/20 12:08上午

pip install moviepy==1.0.3 -i https://pypi.doubanio.com/simple
安装成功.......


py需求

撈出資料夾下所有檔案(多層)
檔案容量>一定大小才顯示

承上
找出這些大檔的影片格式 若大於小於特定格式 顯示出來


改名
資料夾下的檔案 符合條件的字串要改成別的字串

ex:

全部的 good 改成 nice
D:/.../.../.../.../.../folder/ABCD.good.EFG
改成
D:/.../.../.../.../.../folder/ABCD.nice.EFG

資料夾 副檔名皆不變

# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

filename1 = 'D:/_git/vcs/_4.python/_data/picture_mix1.bmp'
filename2 = 'D:/_git/vcs/_4.python/_data/picture_mix2.bmp'

picture_add1.bmp
picture_add2.bmp

newimg.paste(img, mask=img)             # 將PNG檔壓在白底圖片上

image.paste(icon, (0, 0), icon)  # 加入浮水印

移動檔案指標

seek 要以binary開檔 才會正確

seek(偏移量, 起算位置)

起算位置 0 從頭開始算
起算位置 1 從目前位置起算
起算位置 2 從尾開始算

f.seek(0, 0) 將指標移到檔案頭
f.seek(3, 1) 從現在位置往後移動3個字
f.seek(-5, 2) 從最後面往前移動5個字




py之字串處理
1.長度 len
2.子字串
3.搜尋 index find
4.去頭尾空白 lstrip rstrip strip
5.取代 replace
6.分割 split
7.特定開頭與結尾 startswith endswith
8.轉大小寫 upper lower capitalize 全大寫、全小寫、首字大寫

9.運算子 in


在程式尚未完成前 可以在函數內容放上pass
def my_function(xxx):
    pass
之後再來做

hotkey

UE
找下一個	F3
找上一個	ctrl + F3
搜尋		ctrl + F
取代		ctrl + R
前往列GotoLine	ctrl + G

.svg  .webimage是用什麼軟體打開?
python之 PIL或opencv可否讀進這種檔案

matplotlib之繪圖之順序 口訣
(一般)
plot		繪製折線圖
scatter		繪製散點圖
bar、barh	繪製長條圖
hist		繪製直方圖
imshow		繪製圖像

imread	讀圖
savefig	寫圖

座標軸設定
title label xlabel ylabel
axis
xlim ylim
xticks yticks
tickparameter
legend
text grid show
cla()#清除圖表



顏色 rgbcmykw
hist參數 bbss

(進階)


tk順序
建立視窗
Button
Label
Entry
Text
MessageBox
Scale

排版 pack place grid

基本資料型態(4)
int float bool str

DSLT
D: keys() values() items()

orientation : 直方圖方向 'vertical'(垂直, 預設), 'horizontal'(水平)

# ------------------------------------------------------------  # 60個

字典長度
    print(len(c))
字典鍵
    print(list(c.keys()))
字典值
    print(list(c.values()))

# ------------------------------------------------------------  # 60個

# 圖片大小畫素算法
# figsize=(W, H), dpi=100
# 圖片大小 W X H 英吋, 分辨率為 100 px/inch，故圖大小為 W * 100 x H * 100 px


超過兩個\n 變成兩個\n


函數的前後為兩個\n


# ------------------------------------------------------------  # 60個

串列操作
        x[0] = x[num - 1]  # 上次結束x座標成新的起點x座標
        y[0] = y[num - 1]  # 上次結束y座標成新的起點y座標
        del x[1:]  # 刪除舊串列x座標元素
        del y[1:]  # 刪除舊串列y座標元素

# ------------------------------------------------------------  # 60個

和C一樣，python也有 位元運算子 和 位移運算子


位元運算子
&(AND)
|(OR)
~(NOT)
^(XOR)

位移運算子
<<
>>

print 之
用%參數格式化
用format函數格式化



找適合alpha疊加的範例圖片


# ------------------------------------------------------------  # 60個




C:\Program Files\ImageMagick-7.1.1-Q16-HDRI

C:\Program Files\ImageMagick-7.1.1-Q16-HDRI/magick.exe
C:\Program Files\ImageMagick-7.1.1-Q16-HDRI





使用moviepy生成视频时，提示找不到ImageMagick

安裝 ImageMagick

https://imagemagick.org/script/download.php#google_vignette

在下面的官网地址下载软件：
https://imagemagick.org/script/download.php

x86
ImageMagick-7.1.1-26-Q16-HDRI-x86-dll.exe

x64
ImageMagick-7.1.1-26-Q16-HDRI-x64-dll.exe


修改moviepy的配置文件config_defaults.py
位置在安装目录下： 
D:\python3.8\Lib\site-packages\moviepy
C:\Users\david\AppData\Local\Programs\Python\Python38-32\Lib\site-packages\moviepy
之 config_defaults.py

FFMPEG_BINARY = os.getenv('FFMPEG_BINARY', 'ffmpeg-imageio')
#IMAGEMAGICK_BINARY = os.getenv('IMAGEMAGICK_BINARY', 'auto-detect')
IMAGEMAGICK_BINARY = r"C:\Program Files\ImageMagick-7.1.1-Q16-HDRI\magick.exe"

最后一行设置的环境变量是auto-detect，这个在windows机器上很不靠谱，所以看结果是没有找到环境变量；
考虑收到设置地址，精准导航到指定位置；
注释掉最后一行，然后再添加一行


Python 如何安裝 PIL 

PIL(Python Imaging Library)是Python一個强大方便的影像處理函式庫。只支援到 Python 2.7。
PIL官方網站連結已失效。 

Python 3.x 安裝 Pillow

Python 安裝 Pillow 方法如下，
在命列列下使用 PIP 安裝，
$ pip install Pillow

解決
AttributeError: module 'PIL.Image' has no attribute 'ANTIALIAS'

  將
  resized_pil = pilim.resize(newsize[::-1], Image.ANTIALIAS)
  改成
  resized_pil = pilim.resize(newsize[::-1], Image.LANCZOS)


Python風格樣式

PEP8 是 Python 社群共通的風格指南
PEP 8風格指南

PEP是Python Enhancement Proposal的縮寫，通常翻譯為“Python增強提案”。

每個PEP都是一份為Python社群提供的指導Python往更好的方向發展的技術文件，其中的第8號增提案即PEP 8是針對Pyth

使用雙引號
行頭註解為 #空格註解
行尾註解為 空格空格#空格註解

# ------------------------------------------------------------  # 60個

Black是GitHub上的一個開源項目，號稱自己是“決不妥協的代碼排版器（The Uncompromising Code Formatter）”。

Python有一個官方建議的排版規范，叫做PEP 8: Style Guide for Python Code，是Python社區內排版的慣例。Black完全遵循這個規范，包括但不限于：

    使用4個空格縮進（每一級）每一行代碼長度不超過79個字符用兩行空行分隔頂層的函數和類定義等等。

Black本身是用python寫的可執行腳本。安裝非常的簡單，用pip就可以
pip install black

安裝完成之后，對想要重新排版的文件使用如下命令
black source.py  	# black 單檔
black .		 	# black 當前目錄以下所有檔案多層
black . --color --diff	# 不修改，先看一下哪些地方要改，彩色顯示

uncompromising
    KK[ʌnˋkɑmprə͵maɪzɪŋ] DJ[ˋʌnˋkɔmprəmaiziŋ] 
美式
    adj.
    不妥協的，不讓步的；堅定的
    比較級：more uncompro

《幸運的基督徒》
有15個基督徒和15個非基督徒在海上遇險，為了能讓一部分人活下來不得不將其中15個人扔到海里面去，有個人想了個辦法就是大家圍成一個圈，由某個人開始從1報數，報到9的人就扔到海里面，他後面的人接著從1開始報數，報到9的人繼續扔到海里面，直到扔掉15個人。由於上帝的保佑，15個基督徒都倖免於難，問這些人最開始是怎麼站的，哪些位置是基督徒哪些位置是非基督徒。

# ------------------------------------------------------------  # 60個

Python機器學習
1. sklearn(scikit-learn)機器學習
2. TensorFlow深度學習
3. Keras深度學習

# ------------------------------------------------------------  # 60個

python的日期當中分成
1. date(日期)
2. time(時間)
3. datetime(混合date跟time)
4. timedelta(計算歷時期間的型態)
5. timezone(處理時區資訊的型態)

# ------------------------------------------------------------  # 60個

名称：Black
描述：毫不妥协的 Python 代码格式化工具

black風格

引數內的等號 兩邊不用空白

前# 直接#, 一空白後寫字
後# 兩空白後一#, 一空白後寫字

檔案之中最多兩行空白

檔尾不留空白

def前後留兩行空白

print(psutil.disk_usage("硬碟 device 名稱"))  # 指定硬碟資訊 這一行有問題 black過不了
print("檔案 :", filename)  這一行有問題 black過不了
雙引號內有中文?

for-迴圈內不能打印?!?!

# ------------------------------------------------------------  # 60個

randint 的差別

   random.randint(st, sp)    含頭尾, 一次只能產出一個
np.random.randint(st, sp, N) 不含尾, 一次可產出N個

串列運算子
+	連接兩個串列元素
*	複製串列元素
=	複製串列的記憶體位址
in	判斷資料是否在串列內
not in	判斷資料是否不在串列內


Surface.blit()		重新繪製一個圖像
Surface.convert()	將Surface物件作複製, 副本可以重設像素
Surface.convert_alpha()	將Surface物件作複製, 適用於去背的圖片
Surface.fill()		以單色填滿Surface物件
Surface.get_size()	取得Surface物件的大小
Surface.get_rect()	取得Surface物件的矩形區域


tkinter除了本身的模組外 還有兩個擴充的模組
tkinter.tix
tkinter.ttk


tkinter元件
Button		按鈕
Canvas		畫布
Checkbutton	核取方塊
Entry		單行文字標籤
Frame		框 可將元件組成群組
Label		標籤 可顯示文字或圖片
Listbox		清單方塊
Menu		選單
Menubutton	選單元件
Message		對話方塊
Radiobutton	選項按鈕
Scale		滑桿
Scrolllbar	捲軸
Text		多行文字標籤
Toplevel	建立子視窗容器

# ------------------------------------------------------------  # 60個

套件(package) : 多個模組組合在一起
套件就是一個模組庫 函式庫

# ------------------------------------------------------------  # 60個

Numpy 知識
1-0 建議閱讀書籍
1-1 陣列ndarray
1-2 Numpy的資料型態
1-3 使用array( )建立一維或多維陣列
1-4 使用zeros( )建立內容是0的多維陣列
1-5 使用ones( )建立內容是1的多維陣列
1-6 使用random.rantint( )建立隨機數陣列
1-7 使用arange( )函數建立陣列數據
1-8 使用linspace( )函數建立陣列
1-9 使用reshape( )函數更改陣列形式
 
# ------------------------------------------------------------  # 60個

如何撈出目前已安裝之模組與其版本?以期在另一台電腦上一次安裝

webbrowser如何增加頁箋

cmd / where python	//了解目前電腦安裝多少版本

cmd / python --version	//了解目前命令提示字元視窗執行Python的版本


Python IDLE設定

Options/Shell_Ed/
At Start of Run(F5) 改選 No Prompt	#預設直接存檔 直接執行
勾選 Show line numbers in new windows	#加列號

避免使用
from <module_name> import *
除非沒辦法

sum_ = 0    # sum是內建函數, 不適合當作變數, 所以加上 _ 

n = int(input("請輸入整數:"))
sum_ = sum(range(n + 1))
print(f"從1到{n}的總和是 = {sum_}")


python沒有字元資料結構 字元就是長度為1的字串

python_data_type
數值 (整數浮點數)
布林
"" 字串 ""	str
{} 字典 集合	D S
[] 串列		L
() 元組		T

python預設基本函數
range
int
float
str

檔案讀寫 jieba用

# - pandas学习参考： [十分钟搞定pandas](http://www.cnblogs.com/chaosimple/p/4153083.html)

# ------------------------------------------------------------  # 60個

標準list  由list組成的list

鼠牛虎兔龍蛇 馬羊猴雞狗豬
r g b k w y m c  

animals = {'鼠' : ('mouse', 3),
           '牛' : ('ox', 48),
           '虎' : ('tiger', 33),
           '兔' : ('rabbit', 8),
           '龍' : ('dragon', 38),
           '蛇' : ('snake', 16),
           '馬' : ('horse', 31),
           '羊' : ('goat', 29),
           '猴' : ('monkey', 22),
           '雞' : ('chicken', 5),
           '狗' : ('dog', 17),
           '豬' : ('pig', 42),
           }

animals = {'鼠' : 3, '牛' : 48, '虎' : 33, '兔' : 8, '龍' : 38}


'米老鼠',
'班尼牛',
'跳跳虎',
'彼得兔',
'豆豆龍',
'貪吃蛇',
'草泥馬',
'喜羊羊',
'山道猴',
'肯德雞',
'貴賓狗',
'佩佩豬'
中文名	英文名	體重	代表人物
鼠	mouse	3	米老鼠
牛	ox	48	班尼牛
虎	tiger	33	跳跳虎
兔	rabbit	8	彼得兔
龍	dragon	38	豆豆龍
蛇	snake	16	貪吃蛇
馬	horse	31	草泥馬
羊	goat	29	喜羊羊
猴	monkey	22	山道猴
雞	chicken	5	肯德雞
狗	dog	17	貴賓狗
豬	pig	42	佩佩豬


''' & '''  可執行的 但不執行的

""" & """ 放不能執行的

這樣才可做到用 ''' 包圍 """, 可以簡易地跳過不要執行的程式

cur_path = os.path.dirname(__file__) # 取得目前路徑

# ------------------------------------------------------------  # 60個

"""
暫存資料 全

"""
----------------常用的程式片段 ST cccc----------------

import datetime
print(f"現在時刻 : {datetime.datetime.now()}")

foldername = 'D:/_git/vcs/_1.data/______test_files5'

filename = 'D:/_git/vcs/_4.python/_data/picture1.jpg'
filename = 'D:/_git/vcs/_1.data/______test_files1/__pic/_gif/SpongeBob.gif'

video_filename = "D:/_git/vcs/_4.python/opencv/data/_video/spiderman.mp4"

filename = 'tmp_' + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + '.csv'
filename = 'tmp_' + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + '.jpg'

filename = 'D:/_git/vcs/_1.data/______test_files1/__RW/_word/python_docx1.docx'

filename1 = 'D:/_git/vcs/_4.python/_data/elephant.jpg'
filename2 = 'D:/_git/vcs/_4.python/_data/tiger.jpg'
filename3 = 'D:/_git/vcs/_4.python/_data/bear.jpg'

filenames = [filename1, filename2, filename3]

for filename in filenames:
    print(filename)


import datetime
now = datetime.datetime.now().strftime("%Y/%m/%d %H:%M:%S")
print("現在時間 :", now)

print('-' * 60)	#60個

#設定中文字型及負號正確顯示
#設定中文字型檔
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei" # 將字體換成 Microsoft JhengHei	微軟正黑體
#設定負號
plt.rcParams["axes.unicode_minus"] = False # 讓負號可正常顯示

plt.show()  #將圖表呈現出來

plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"  #也可設mingliu或DFKai-SB

格式化列印語法    
print("{}已被儲存完畢".format(sys.argv[1]))
score = int(input('請輸入第{}號的成績:(-1結束)'.format(no)))

    person1={"name":"Amy","phone":"049-1234567","age":20}
    person2={"name":"Jack","phone":"02-4455666","age":25}
    person3={"name":"Nacy","phone":"04-9876543","age":17}
    persons=[person1,person2,person3]


def submit():
    username = request.values['username']
    password = request.values['password']
    if username=='david' and password=='1234':
        return '歡迎光臨本網站！'
    else:
        return '帳號或密碼錯誤！'

#!/usr/bin/python
# -*- coding: UTF-8 -*-    #告訴Python直譯器檔案編碼為UTF-8

for p in photos:
        image = p['images'][0]
        filename = image['source'].split('/')[-1].split('?')[0]
        print(filename)
        fp = open('fb-images/'+filename, 'wb')
        pic = requests.get(image['source'], stream=True)
        shutil.copyfileobj(pic.raw, fp)
        fp.close()

print("有無錢號的差異")
print("無錢號 : " + "cos(x^2)")
print("有錢號 : " + "$cos(x^2)$")
  
# ------------------------------------------------------------  # 60個

fig = plt.figure()

x_st = 0.15
y_st = 0.60
w = 0.7
h = 0.3
pic1 = fig.add_axes([x_st, y_st, w, h])

pic1.set_ylabel('Voltage [V]')
pic1.set_title('A sine wave')

data = sp.find_all('span', {'id':'Showtd'})
rows = data[0].find_all('tr')

plt有此語法否?
plt.gcf().set_size_inches(12, 14)


    apiURL='%s/update?api_key=%s&field1=%s' %(host, api_key, value) 
    print(apiURL)

  
apiURL='%s/channels/%s/feeds.json?api_key=%s&results=%d' %(host,ChannelID, api_key,records) 
print(apiURL)

# ------------------------------------------------------------  # 60個

sys.stdout = sys.stderr
print('usage: findlinksto pattern directory ...')

# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個

sys.exit(main(sys.argv[1:], sys.stdout))

sys.stderr.write('%s: %s\n%s' % (sys.argv[0], msg, usage))
sys.stderr.write("%s: %s\n" % (sys.argv[0], msg))

print("%s:%d:%s" % (filename, row, line), end = '')

//xil_printf("david0217: %s:%s(%d) ST setup g_exposure = %d\r\n",__FILE__,__func__,__LINE__, g_exposure);

david1031: ../src/vid_io_intf.c:vid_io_intf_init(279) FMC IMAGEON card not exist

字串的用法
split replace
            lang, encoding = locale.split('.')[:2]
            encoding = encoding.replace('-', '')
            encoding = encoding.replace('_', '')
    if test_func_name.startswith("test_"):

# ------------------------------------------------------------  # 60個

自定義版本 資料

__version__ = "1.1"
__author__ = 'Raymond Hettinger'

print("msgfmt.py", __version__)

print('msgid_plural not preceded by msgid on %s:%d' % (infile, lno), file=sys.stderr)
print('plural without msgid_plural on %s:%d' % (infile, lno), file=sys.stderr)
print('ERROR: %a -> %a != %a' % (k, locale.normalize(k), v), file=sys.stderr)

print('    %-40s%a,' % ('%a:' % k, v))
print('#    removed %a' % k)
print('#    updated %a -> %a to %a' % (k, olddata[k], data[k]))

# ------------------------------------------------------------  # 60個

print(__doc__ % globals())

print("-"*70)

# ------------------------------------------------------------  # 60個def chop(line):

    if line.endswith("\n"):
        return line[:-1]
    else:
        return line


def parse(filename):

    with open(filename, encoding='latin1') as f:
        lines = list(f)
    data = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line[:1] == '#':
            continue
        locale, alias = line.split()
        
        # Fix non-standard locale names, e.g. ks_IN@devanagari.UTF-8
        if '@' in alias:
            alias_lang, _, alias_mod = alias.partition('@')
            if '.' in alias_mod:
                alias_mod, _, alias_enc = alias_mod.partition('.')
                alias = alias_lang + '.' + alias_enc + '@' + alias_mod
    return data

def parse_glibc_supported(filename):

    with open(filename, encoding='latin1') as f:
        lines = list(f)
    data = {}
    for line in lines:
        line = line.strip()
        if not line:
            continue
        if line[:1] == '#':
            continue
        line = line.replace('/', ' ').strip()
        line = line.rstrip('\\').rstrip()
        words = line.split()
        if len(words) != 2:
            continue

# ------------------------------------------------------------  # 60個
bind的用法：控件.bind(event, handler),其中event是tkinter已經定義好的的事件，handler是處理器，可以是一個處理函數，如果相關事件發生, handler 函數會被觸發, 事件對象 event 會傳遞給 handler 函數
基本所有控件都能bind

常見event有：

鼠標單擊事件：
鼠標左鍵點擊為 <Button-1>,
鼠標中鍵點擊為 <Button-2>,
鼠標右鍵點擊為 <Button-3>,
向上滾動滑輪為 <Button-4>,
向下滾動滑輪為 <Button-5>.

鼠標雙擊事件.：
鼠標左鍵點擊為 <Double-Button-1>,
鼠標中鍵點擊為 <Double-Button-2>,
鼠標右鍵點擊為 <Double-Button-3>.

鼠標釋放事件：
鼠標左鍵點擊為 <ButtonRelease-1>,
鼠標中鍵點擊為 <ButtonRelease-2>,
鼠標右鍵點擊為 <ButtonRelease-3>.
鼠標相對當前控件的位置會被存儲在 event 對象中的 x 和 y 字段中傳遞給回調函數.

鼠標移入控件事件：<Enter>

獲得焦點事件：<FocusIn>

鼠標移出控件事件: <Leave>

失去焦點事件:<FocusOut>

鼠標按下移動事件：
鼠標左鍵點擊為 <B1-Motion>,
鼠標中鍵點擊為 <B2-Motion>,
鼠標右鍵點擊為 <B3-Motion>.
鼠標相對當前控件的位置會被存儲在 event 對象中的 x 和 y 字段中傳遞給回調函數.

鍵盤按下事件:<Key>，event中的keysym ,keycode,char都可以獲取按下的鍵【其他想要獲取值的也可以先看看event中有什么】
鍵位綁定事件：<Return>回車鍵，<BackSpace>,<Escape>,<Left>,<Up>,<Right>,<Down>…….
控件大小改變事件：<Configure>，新的控件大小會存儲在 event 對象中的 width 和 height 屬性傳遞. 有些平臺上該事件也可能代表控件位置改變.


    Event中的屬性：
        widget：產生事件的控件
        x, y：當前鼠標的位置
        x_root, y_root：當前鼠標相對于屏幕左上角的位置，以像素為單位。
        char：字符代碼（僅限鍵盤事件），作為字符串。
        keysym：關鍵符號（僅限鍵盤事件）。
        keycode：關鍵代碼（僅限鍵盤事件）。
        num：按鈕號碼（僅限鼠標按鈕事件）。
        width, height：小部件的新大小（以像素為單位）（僅限配置事件）。
        type：事件類型。

# ------------------------------------------------------------  # 60個
 
#width 選項的單位是文字單位，而不是畫素

字串處理

#url = input("請輸入網址：")
url = 'https://www.google.com.tw/'
if url.startswith("http://") or url.startswith("https://"):
    print("輸入的網址格式正確！")
else:
    print("輸入的網址格式錯誤！")



#熊貓是python的excel

# ------------------------------------------------------------  # 60個

啟用一個測試用的本地端伺服器
python -m http.server -d www

瀏覽器輸入
localhost:8000
就可以看到www資料夾下的檔案列表

DOM	Document Object Model

# ------------------------------------------------------------  # 60個

def make_backup(filename):
    import os, os.path
    backup = filename + '~'
    if os.path.lexists(backup):
        try:
            os.remove(backup)
        except OSError:
            print("Can't remove backup %r" % (backup,), file=sys.stderr)
        # end try
    # end if
    try:
        os.rename(filename, backup)
    except OSError:
        print("Can't rename %r to %r" % (filename, backup), file=sys.stderr)
    # end try
# end def make_backup



    fp = open(substfile, 'r')
    lineno = 0
    while 1:
        line = fp.readline()
        if not line: break
        lineno = lineno + 1
        try:
            i = line.index('#')
        except ValueError:
            i = -1          # Happens to delete trailing \n
        words = line[:i].split()
        if not words: continue
        if len(words) == 3 and words[0] == 'struct':
            words[:2] = [words[0] + ' ' + words[1]]
        elif len(words) != 2:
            err(substfile + '%s:%r: warning: bad line: %r' % (substfile, lineno, line))
            continue
        if Reverse:
            [value, key] = words
        else:
            [key, value] = words
        if value[0] == '*':
            value = value[1:]
        if key[0] == '*':
            key = key[1:]
            NotInComment[key] = value
        if key in Dict:
            err('%s:%r: warning: overriding: %r %r\n' % (substfile, lineno, key, value))
            err('%s:%r: warning: previous: %r\n' % (substfile, lineno, Dict[key]))
    fp.close()






        os.rename(filename, filename + '~')


    print("%d objects before, %d after" % (before, after))


    if os.path.isdir(file) and not os.path.islink(file):
        
        print("checking", file, "...", end=' ')
            print("%r lines %d-%d" % (file, s+1, e+1))
            if os.path.exists(bak):
                os.remove(bak)
            os.rename(file, bak)



            outfile = os.path.basename(filename)


def usage():
    sys.stderr.write(__doc__ % globals())

sys.stderr.write(msg)

# ------------------------------------------------------------  # 60個

IFTTT	IF This Then That
網路自動連結工具

import PySimpleGUI as sg
import shutil
import os
import sys

layout = [[sg.Text('PyInstaller EXE Creator', font='Any 15')],
              [sg.Text('Source Python File'), sg.Input(key='-sourcefile-', size=(45, 1)),
               sg.FileBrowse(file_types=(("Python Files", "*.py"),))],
              [sg.Text('Icon File'), sg.Input(key='-iconfile-', size=(45, 1)),
               sg.FileBrowse(file_types=(("Icon Files", "*.ico"),))],
              [sg.Frame('Output', font='Any 15', layout=[
                        [sg.Output(size=(65, 15), font='Courier 10')]])],
              [sg.Button('Make EXE', bind_return_key=True),
               sg.Button('Quit', button_color=('white', 'firebrick3')) ],
              [sg.Text('Made with PySimpleGUI (www.PySimpleGUI.org)', auto_size_text=True, font='Courier 8')]]

window = sg.Window('PySimpleGUI EXE Maker', layout, auto_size_text=False, auto_size_buttons=False, default_element_size=(20,1), text_justification='right')

# ------------------------------------------------------------  # 60個

@app.route('/user/<username>')
def show_user(username):
    return 'User Name is {}'.format(username)

if __name__ == '__main__':
    app.run()

encoding = 'utf-8-sig'	編碼設定為將BOM去除的的utf-8編碼

https://pythex.org/

# ------------------------------------------------------------  # 60個

    simpleaudio：播放WAV文件和NumPy數組。
    winsound：播放WAV文件或鳴響您的系統揚聲器
    https://docs.python.org/3/library/winsound.html

# ------------------------------------------------------------  # 60個

OCR 破解驗證碼

因為驗證碼通常會有很多噪點，
我上網引用了大大寫好的降噪副程式，
先將驗證碼降噪後再進行 OCR 辨識，
會大大的提高成功率。

https://stackoverflow.max-everyday.com/2019/06/python-opencv-denoising/

# ------------------------------------------------------------  # 60個

Python 以模組名稱 __name__ 分辨程式執行模式


# ------------------------------------------------------------  # 60個

MapKeyboard 重設鍵盤按鍵功能、讓指定按鍵失效！（remap鍵盤、停用按鍵）
https://123.briian.com/forum.php?mod=viewthread&tid=3668
MapKeyboard v1.5 停用鍵盤按鍵、將按鍵指定其他功能 REMAP
https://123.briian.com/forum.php?mod=viewthread&tid=3668

reg add "HKCU\Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32" /f /ve

on-line compiler
https://www.tutorialspoint.com/execute_python_online.php
https://www.tutorialspoint.com/codingground.htm

time
https://tw.piliapp.com/time-now/tw/taipei/+

同步不同台電腦的python套件之phthon程式

需安裝之套件做成一個list

檢查本機電腦是否有安裝此套件
若無 則安裝之

# ------------------------------------------------------------  # 60個

http://the.earth.li/~sgtatham/putty/latest/x86/putty.exe

GET
將資料全部寫在URL中，就像你寫明信片一樣，傳遞上較不安全。

GET加上參數的格式：https://www.example.com/index.html?key1=value1&key2=value2

POST
將資料寫在內部，就像你寫信然後裝進信封袋一樣，傳遞上比較安全且傳遞的資訊可以比較多。

from machine import Pin, PWM

pitches = {
    'C':261, # D0
    'D':294, # Re
    'E':329, # Mi
    'F':349, # Fa
    'G':392, # So
    'A':440, # La
    'B':493, # Si
    'S':0    # Stop
}

music = (
    ('C',1),('C',1),('G',1),('G',1),('A',1),('A',1),('G',2),
    ('F',1),('F',1),('E',1),('E',1),('D',1),('D',1),('C',2),
    ('G',1),('G',1),('F',1),('F',1),('E',1),('E',1),('D',2),
    ('G',1),('G',1),('F',1),('F',1),('E',1),('E',1),('D',2),
    ('C',1),('C',1),('G',1),('G',1),('A',1),('A',1),('G',2),
    ('F',1),('F',1),('E',1),('E',1),('D',1),('D',1),('C',1)
)

speed=400 # 設定節拍速度
period=10 # 設定每拍停頓時間

buzzer = PWM(Pin(14, Pin.OUT), duty=1000) # D5
try:
    for tone,tempo in music:
        if (tone=="S"):
            buzzer.duty(0) # 靜音
        else:
            buzzer.duty(1000)
            buzzer.freq(pitches[tone])
        time.sleep_ms(tempo*speed)
        print(pitches[tone])
        #以靜音設定每拍間稍為停頓
        buzzer.duty(0)         # 靜音
        time.sleep_ms(period)  # 停頓時間
    buzzer.deinit()
except:  # CTRL + C 中斷
    buzzer.deinit()       


# ------------------------------------------------------------  # 60個


----------------import os 大集合----------------




----------------import time 大集合----------------

# ------------------------------------------------------------  # 60個

        print("%s:" % func.__name__.replace("pi_", ""))
        print("result: %s" % str(x))

# ------------------------------------------------------------  # 60個


                "client001": {
                    "fee": 1000.0,
                    "expiration_date": datetime(2020, 1, 3),
            {"fee": 1000.0, "expiration_date": datetime(2020, 1, 3)},
            "client001", expiration_date=datetime(2020, 1, 4)
            {"fee": 1000.0, "expiration_date": datetime(2020, 1, 4)},

                    "expiration_date": datetime(2020, 1, 3),
            {"fee": 1000.0, "expiration_date": datetime(2020, 1, 3)},
            "client001", expiration_date=datetime(2020, 1, 4)
            {"fee": 1000.0, "expiration_date": datetime(2020, 1, 4)},

# ------------------------------------------------------------  # 60個
#攔截ctrl-C
import math, time, sys, os

LINE_CHAR = chr(9608)  # Character 9608 is a solid block.
print(LINE_CHAR, end='', flush=False)


try:
    while True:

        print('Press Ctrl-C to quit.', end='', flush=True)

        print('a')

        time.sleep(1)  # Pause for a bit.

except KeyboardInterrupt:
    print('Rotating Cube, by Al Sweigart al@inventwithpython.com')
    sys.exit()  # When Ctrl-C is pressed, end the program.

# ------------------------------------------------------------  # 60個

----------------print 大集合 pppp----------------

title = "Ming-Chi Institute of Technology"
print(f"/{title.center(50)}/")
dt = "Department of ME"
print(f"/{dt.ljust(50)}/")
site = "JK Hung"
print(f"/{site.rjust(50)}/")
print(f"/{title.zfill(50)}/")

----------------字串處理 大集合----------------

return fullpath.endswith(".py") or fullpath.endswith(".pyw")

# ------------------------------------------------------------  # 60個

            f = open(path)
        while True:
            line = f.readline()
            if line.startswith("END"):
                break

            L = int(line.split()[1])
            key = f.read(L)
            result.append(key)
            f.readline()
            line = f.readline()
            assert line.startswith("V ")
            L = int(line.split()[1])
            value = f.read(L)
            f.readline()
        f.close()


print()

for i in range(30):
    print("webpage{}.png".format(i))

f.write("    '%s':\t%s,  \t# %s\n" % (name,charcode,comment))
f.write('\n}\n')

# ------------------------------------------------------------  # 60個

				發送e-mail
				
				import requests
				
				def send_simple_message():
				    return requests.post(
				        "https://api.mailgun.net/v3/YOUR_DOMAIN_NAME/messages",
				        auth=("api", "key-558f*******3227e7"),
				        data={"from": "Excited User <skynet.tw@gmail.com>",
				              "to": ["minhuang@nkust.edu.tw"],
				              "subject": "Test mail from mailgun",
				              "text": "這是一個測試郵件"})
				
				send_simple_message()

大專院校校別學生數 CSV格式
https://data.gov.tw/dataset/6231


農產品交易行情 CSV JSON XML格式
https://data.gov.tw/dataset/8066


首頁-行政院農業委員會資料開放平台
https://data.coa.gov.tw/
https://data.coa.gov.tw/index.aspx


高科大焦點新聞網頁
https://ccet.nkust.edu.tw/p/403-1135-1046-1.php



# ------------------------------------------------------------  # 60個



print("The pysource module is not le search will be done.", file=sys.stderr)

# ------------------------------------------------------------  # 60個

https://www.dreamstime.com/free-images_pg1

https://www.dreamstime.com/free-images_pg1

# ------------------------------------------------------------  # 60個

content='''Hello Python
中文字測試
Welcome
'''

f=open('file1aaa.txt','w')
f.write(content)
f.close()

# ------------------------------------------------------------  # 60個

from urllib.parse import urlparse

print('用 urlparse 解析一個網址')

url = 'http://taqm.epa.gov.tw:80/pm25/tw/PM25A.aspx?area=1'
up = urlparse(url)
print(up) 

print("scheme={}".format(up.scheme)) # http
print("netloc={}".format(up.netloc)) # taqm.epa.gov.tw
print("port={}".format(up.port))     # 80
print("path={}".format(up.path))     # /pm25/tw/PM25A.aspx
print("query={}".format(up.query))   # area=1

# ------------------------------------------------------------  # 60個

import requests,json

url="https://graph.facebook.com/v3.2/me/posts?fields=message%2Ccreated_time&until=2016-09-01&since=2016-01-01&access_token=EAADAqsBw2wsBAL9vAlc8YZBZBpIClS2c0xBs0CdCOK1wZBW8lZCISy2CY2qUyG6waEYTNQhSZB45zb5ky8B9mk4SdZC8qZBUUdHmJnpB1q7owbmOt0mIC0SGhAHBFEZBZAMqRvvTFfJcWSvkKjXiP3l9qZCrlPyadqO6JUYDpsTmEtPR59CtR9upr0HdHesJIEMLlCNg0xP5c04AZDZD"
data = json.loads(requests.get(url).text) # 讀取資料並轉成 json 

for d in data['data']: # 讀取 Key 名稱為 data 的定典資料 
    if 'message' in d: # 確認 message 存在
        print("message:{}".format(d['message']))
        print("created_time:{}".format(d['created_time']))
        print("id:{}".format(d['id']))
        print()
        

print("{0:<15s}{1:<15s}{2:<15s}{3:<15s}".format(
    "ASCII Code", "Character", "Frequency", "Code"))  
    
for i in range(10):
    print("{0:<15d}{1:<15s}{2:<15d}{3:<15s}".format(i, chr(i), 123, 'abc'))
 

MAXIMUM_CAPACITY = 2 ** 30 


'''
text = open('result.txt').read().strip()
print("驗證碼為 " + text)
'''
# ------------------------------------------------------------  # 60個

        def print_three_column(lst):
            lst.sort(key=str.lower)
            # guarantee zip() doesn't drop anything
            while len(lst) % 3:
                lst.append("")
            for e, f, g in zip(lst[::3], lst[1::3], lst[2::3]):
                print("%-*s   %-*s   %-*s" % (longest, e, longest, f,
                                              longest, g))

            assert not self.inplace
            basename, tail = os.path.splitext(ext_filename)
            newname = basename + "_failed" + tail
            if os.path.exists(newname):
                os.remove(newname)
            os.rename(ext_filename, newname)

        if not os.path.exists(self.build_temp):
            os.makedirs(self.build_temp)
        ret = os.system(
            '%s -print-multiarch > %s 2> /dev/null' % (cc, tmpfile))

        if not os.path.exists(self.build_temp):
            os.makedirs(self.build_temp)
        ret = os.system(
            'dpkg-architecture %s -qDEB_HOST_MULTIARCH > %s 2> /dev/null' %
            (opt, tmpfile))

        ret = os.system('%s -E -v - </dev/null 2>%s 1>/dev/null' % (gcc, tmpfile))
        

            cmd = ("echo '' | %s -Wextra -Wno-missing-field-initializers -E - "
                   "> /dev/null 2>&1" % cc)
            ret = os.system(cmd)
            if ret >> 8 == 0:
                extra_compile_args.extend(['-Wextra',
                                           '-Wno-missing-field-initializers'])


                cmd = "cd %s && env CFLAGS='' '%s/configure' %s" \
                      % (ffi_builddir, ffi_srcdir, " ".join(config_args))

                res = os.system(cmd)
                if res or not os.path.exists(ffi_configfile):
                    print("Failed to configure _ctypes module")
                    return False

# ------------------------------------------------------------  # 60個

HTML之註解
<!--
程式名稱：artwebsite.jsp
說明：美工網頁
開發者：chmei
開發日期：2013.12.22
修改者：syyu
修改日期：2016.9.5
版本：ver2.0
-->

webbrowser做讀取local_html_file

# ------------------------------------------------------------  # 60個

http://data.ntpc.gov.tw/od/data/api

text() 在Axes物件的任意位置增加文字

分析網頁原始碼:按滑鼠右鍵，點選檢視網頁原始碼按鈕

import requests
#帳號密碼登入
r = requests.get('https://irs.zuvio.com.tw/irs/login', auth=('jykuo@ntut.edu.tw', '????'))
print(r.status_code)
print(r.text)

import requests
#帳號密碼登入
r = requests.get('http://bbs-mychat.com/login.php', auth=('bunshue', 'jp6rmp4'))
print(r.status_code)
print(r.text)


import requests
# 資料
my_data = {'key1': 'value1', 'key2': 'value2'}
# 將資料加入POST 請求中
r = requests.post('http://httpbin.org/post', data = my_data)
print(r.text)
# 要上傳的檔案
my_files = {'my_filename': open('A.py', 'rb')}
# 將檔案加入POST 請求中
r = requests.post('http://httpbin.org/post', files = my_files)
print(r.status_code)

# ------------------------------------------------------------  # 60個

https://user.gamer.com.tw/login.php

# ------------------------------------------------------------  # 60個

http://the.earth.li/~sgtatham/putty/latest/x86/putty.exe

                        
'''
# 題問說明
question_description = "[1]牡羊座 [2]金牛座 [3]雙子座 [4]巨蟹座 [5]獅子座 [6]處女座 [7]天秤座 [8]天蠍座 [9]射手座 [10]摩羯座 [11]水瓶座 [12]雙魚座，請選擇星座(僅能填數字):"

# 限制填寫內容為數字
while True:
    ans_data = input(question_description)
    # ans_data為數字且數值介於1~12
    if ans_data.isdigit() == True and int(ans_data) > 0 and int(ans_data) < 13:
        break
    else:
        pass
'''


url = 'https://oldsiao.neocities.org/'

html_data = get_html_data1(url)
if html_data == None:
    print('無法取得網頁資料')
    sys.exit(1)	#立刻退出程式

html_data.encoding = 'UTF-8'    # 設定讀取編碼(預設 UTF-8)
soup = BeautifulSoup(html_data.text, 'html.parser')

print("使用 BeautifulSoup 分析網頁")
print("取得網頁標題", soup.title)
print("取得網頁標題", soup.title.text)
                     
                        

# ------------------------------------------------------------  # 60個


# ------------------------------------------------------------  # 60個

'''
list [] append
files = ['da1.c','da2.py','da3.py','da4.java']
py = []
squares = []                     # 建立空串列

'''


import requests

user_key = "你的氣象API授權碼"
doc_name = "F-C0032-001"

cities = ["臺北","新北","桃園","臺中","臺南","高雄","基隆","新竹","嘉義"]  #市
counties = ["苗栗","彰化","南投","雲林","嘉義","屏東","宜蘭","花蓮","臺東","澎湖","金門","連江"]  #縣

def sendLUIS(event, mtext):  #LUIS
    try:
        r = requests.get('https://westus.api.cognitive.microsoft.com/luis/prediction/v3.0/apps/be857f50-efbf-4487-a8bb-b1ab1e4819b0/slots/production/predict?subscription-key=b70c437cffee487b9ab2aa9ed6faaac6&verbose=true&show-all-intents=true&log=true&query=' + mtext)
        result = r.json()
        city = ''
        if result["prediction"]['topIntent'] == '縣市天氣':
            city = result["prediction"]['entities']['地點'][0]

        if city != '':  #天氣類地點存在
            flagcity = False  #檢查是否為縣市名稱
            city = city.replace('台', '臺')  #氣象局資料使用「臺」
            if city in cities:  #加上「市」
                city += '市'
                flagcity = True
            elif city in counties:  #加上「縣」
                city += '縣'
                flagcity = True
            if flagcity:  #是縣市名稱
                weather = city + '天氣資料：\n'             
                api_link = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&downloadType=WEB&format=JSON" % (doc_name,user_key)
                datas = requests.get(api_link).json()
                column = ['天氣狀況','最高溫','最低溫','舒適度','降雨機率(%)']
                for data in datas['cwbopendata']['dataset']['location']:
                    if data['locationName'] == city:
                        for i in range(len(data['weatherElement'])):
                            weather += column[i] + ':'
                            weather += data['weatherElement'][i]['time'][0]['parameter']['parameterName'] + '\n'
                        weather = weather[:-1]  #移除最後一個換行
                        break                       
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=weather))
            else:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='無此地點天氣資料！'))
        else:  #其他未知輸入
            text = '無法了解你的意思，請重新輸入！'
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=text))            
    except:
       line_bot_api.reply_message(event.reply_token, TextSendMessage(text='執行時產生錯誤！'))


# ------------------------------------------------------------  # 60個

np.arange(10)

np.arange(3, 10)

np.arange(3, 10, 0.5)

A = np.arange(10)

# ------------------------------------------------------------  # 60個

print 格式化

name = "炎龍"
job = "老師"

print(f"你好, 我叫{name}, 我的工作是{job}。")

name = 'A機台'
output = 3.124000000000001
print(f"在{name}, 我的輸出是 {output:.2f}。")

行家超愛的 list comprehension
[i**2 for i in range(10)]

# ------------------------------------------------------------  # 60個

        return "%s %s %2d %02d:%02d:%02d %04d" % (
            _DAYNAMES[weekday],
            _MONTHNAMES[self._month],
            self._day,
            self._hour, self._minute, self._second,
            self._year)

# ------------------------------------------------------------  # 60個

innum = 0
list1 = []
while(innum != -1):
    innum = int(input("請輸入正整數 (-1：結束)："))
    list1.append(innum)
list1.pop()
print("共輸入 %d 個數" % len(list1))
print("最大數為：%d" % max(list1))
print("最小數為：%d" % min(list1))
print("輸入數的總和為：%d" % sum(list1))
print("輸入數由大到小排序為：{}".format(sorted(list1, reverse=True)))

# ------------------------------------------------------------  # 60個

list的排列要指名欄位
sc.sort(key=lambda x:x[5],reverse=True)     # 依據總分高往低排序


# 以下依座號排序
sc.sort(key=lambda x:x[0])                  # 依據座號排序

# ------------------------------------------------------------  # 60個

字典
dict = {'Name': 'Zara', 'Age': 7, 'Class': 'First'}

dict['Age'] = 8 # 修改資料
dict['School'] = "DPS School" # 新增資料

print("dict['Age']: ", dict['Age'])
print("dict['School']: ", dict['School'])

# ------------------------------------------------------------  # 60個

 Python列表：	//操作方式很像字串
 
list1 = ['physics', 'chemistry', 1997, 2000]
list2 = [1, 2, 3, 4, 5, 6, 7 ]
list3 = ["a", "b", "c", "d"]

print "list1[0]: ", list1[0]
print "list2[1:5]: ", list2[1:5]
 
# ------------------------------------------------------------  # 60個

刪除列表中的元素：

要刪除列表的元素，可以使用del語句，如果知道哪些元素要刪除；或如果你不知道那麼使用remove()方法。例子：

list1 = ['physics', 'chemistry', 1997, 2000]
print list1
del list1[2]
print "After deleting value at index 2 : "
print list1

基本列表操作：
Python 表達式 	結果 				描述
len([1, 2, 3]) 	3 				長度
[1, 2, 3] + [4, 5, 6] 	[1, 2, 3, 4, 5, 6] 	串聯
['Hi!'] * 4 	['Hi!', 'Hi!', 'Hi!', 'Hi!'] 	重複
3 in [1, 2, 3] 	True 				成員
for x in [1, 2, 3]: print x, 	1 2 3 		迭代

# ------------------------------------------------------------  # 60個

# *args 與 **kwargs 選用性與關鍵字參數

def foo(required, *args, **kwargs):
    print(required)
    if args:
        print(args)
    if kwargs:
        print(kwargs)


foo('hello')

print('')

foo('hello', 1, 2, 3)

print('')

foo('hello', 1, 2, 3, key='value', key2=999)

# ------------------------------------------------------------  # 60個

# lambda: 只有單一運算式的匿名函式

add = lambda x, y: x + y

print(add(5, 3))

print((lambda x, y: x + y)(5, 3))

# ------------------------------------------------------------  # 60個

# 在 sorted() 使用 lambda 匿名函式

tuples_list = [(1, 'd'), (2, 'b'), (4, 'a'), (3, 'c')]


print(sorted(tuples_list))

print(sorted(tuples_list, key=lambda x: x[1]))

print(sorted(range(-5, 6), key=lambda x: x ** 2))

# ------------------------------------------------------------  # 60個

import zipfile

with zipfile.ZipFile('檔案路徑.zip', 'w') as zipf:
    zipf.write('要壓縮的檔案路徑', arcname='壓縮檔案中的名稱')


import zipfile

with zipfile.ZipFile('檔案路徑.zip', 'r') as zip_ref:
    zip_ref.extractall('解壓縮目標資料夾')

"""
程式名稱：九九乘法表
"""
for x in range(1, 10):
    for y in range(1, 10):
        print("{0}*{1}={2: ^2}".format(y, x, x * y), end=" ")
    print()

# ------------------------------------------------------------  # 60個

資料產生大範例

range

linspace

random

meshgrid

# ------------------------------------------------------------  # 60個

#將一個google drive檔案存成本地檔案

import requests

fontfile = requests.get("https://drive.google.com/uc?id=1QdaqR8Setf4HEulrIW79UEV_Lg_fuoWz&export=download")

with open('taipei_sans_tc_beta.ttf', 'wb') as f:
  f.write(fontfile.content)

# ------------------------------------------------------------  # 60個

text = "這個是測試資料。"
word1 = "這個是"
word2 = "那個是"

print("置換前 :", text)
text = text.replace(word1, word2)
print("置換後 :", text)

plt.plot(x, y)
plt.plot(x, y, color='y')
#plt.plot(x, y, color=(1,1,0))  #RGB
#plt.plot(x, y, color='# FFFF00')  #HEX
#plt.plot(x, y, color='yellow')  #英文全名
#plt.plot(x, y, color='0.5')

x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[16800,20000,21600,25400,12800,20000,25000,14600,32800,25400,18000,10600]
plt.plot(x, y, marker='d',ms=10, mfc='r', mec='b')

x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[16800,20000,21600,25400,12800,20000,25000,14600,32800,25400,18000,10600]

plt.plot(x, y, marker='.')

x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[200000,180000,175000,215000,280000,320000,90000,365000,318000,198000,268000,348000]

plt.plot(x, y, marker='*')

x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[200000,180000,175000,215000,280000,320000,90000,365000,318000,198000,268000,348000]

plt.plot(x, y, lw=8, ls='-.')

x=[1,2,3,4,5,6,7,8,9,10,11,12]
y=[200000,180000,175000,215000,280000,320000,90000,365000,318000,198000,268000,348000]

plt.plot(x, y, marker='D',ms=10, mfc='y', mec='r')


"""
fontfile = requests.get("https://drive.google.com/uc?id=1QdaqR8Setf4HEulrIW79UEV_Lg_fuoWz&export=download")
fontfile = "../taipei_sans_tc_beta.ttf"
with open('taipei_sans_tc_beta.ttf', 'wb') as f:
  f.write(fontfile.content)
"""

同一支小算盤程式(program)執行多次 成為多個獨立的處理程序(process)

iris資料
https://archive.ics.uci.edu/dataset/53/iris

kaggle網站上的iris資料
https://www.kaggle.com/datasets/uciml/iris

D:\_git\vcs\_4.python>python -m pdb test10_new11.py

# ------------------------------------------------------------  # 60個

"""
Python的内置函数
- 数学相关: abs / divmod / pow / round / min / max / sum
- 序列相关: len / range / next / filter / map / sorted / slice / reversed
- 类型转换: chr / ord / str / bool / int / float / complex / bin / oct / hex
- 数据结构: dict / list / set / tuple
- 其他函数: all / any / id / input / open / print / type
"""

"""
Python常用模块
- 运行时服务相关模块: copy / pickle / sys / ...
- 数学相关模块: decimal / math / random / ...
- 字符串处理模块: codecs / re / ...
- 文件处理相关模块: shutil / gzip / ...
- 操作系统服务相关模块: datetime / os / time / logging / io / ...
- 进程和线程相关模块: multiprocessing / threading / queue
- 网络应用相关模块: ftplib / http / smtplib / urllib / ...
- Web编程相关模块: cgi / webbrowser
- 数据处理和编码模块: base64 / csv / html.parser / json / xml / ...
"""

# ------------------------------------------------------------  # 60個

git指令
git.exe pull --progress -v --no-rebase "origin"

# ------------------------------------------------------------  # 60個

網路爬蟲（英語：web crawler）

# ------------------------------------------------------------  # 60個

高	網路類：requests、bs4
	影像類：opencv、PIL、webcam、
	數據類：scipy、scikit-learn、、、、、、、、

中	tk、matplotlib、numpy、pandas、資料庫、各種套件(sys、os、random、time、serial、)、、、、、
	(turtle、pygame、、、)

基	開發環境、IO、資料型態、容器DSLT、流程控制、函數(內建、自訂)、類別、檔案讀寫、、、

# ------------------------------------------------------------  # 60個

Python套件之數據結構 numpy pandas之seris dataFrame
網頁資料四大資料結構 csv json xml html
常用儲存資料結構 csv json

使用webAPI取得網路資料
1. 公開API
2. 認證API -- API key

自己要會的: HTML、正規表示式、物件導向
外部配合: 虛擬環境 自動測試環境 flask Heroku AWS

Python開發環境
1. Python IDE
2. Anaconda Jupyter
3. Visual Studio


OpenCV之
1. 基本使用 open show info save
2. draw
3. cut resize rotate	不改變影像的
4. video + webcam
5. 影像處理1  blur dilate erode....
6. 影像處理2

df.loc["xxx", "yyyy"]	loc索引器
df.iloc[nnn, nnn]	iloc使用index來取資料

建立-讀取-儲存

ok 但是可以看看medium的英文網站
https://medium.com/py-tips-conceptes/%E6%9C%AC%E6%96%87%E7%B4%80%E9%8C%84python%E7%B9%AA%E5%9C%96%E7%9A%84%E6%96%B9%E6%B3%95-%E4%BD%BF%E7%94%A8-seaborn-255b0006eb3e

excel相關之python套件

openpyxl	讀寫.xlsx
xlrd		讀取.xls .xlsx
xlwt		寫入.xls
xlswrite	寫入.xlsx

openpyxl	讀寫.xlsx
openpyxl	讀寫.xlsx
openpyxl	讀寫.xlsx

plt.xticks([])  #隱藏x座標
plt.yticks([])  #隱藏y座標

df的方法

基本常用口訣 做成 python.doc 待印之口訣
python_密技.doc

Python之四大容器 DSLT

複合資料型態 compound data type
D  S  L  T
字 集 串 元
典 合 列 組
{} {} [] ()

Dict	大括號
Set	大
List	中
Tuple	小

#range()回傳整數皆不含尾
range(a)	#0, 1, 2, ..., a-1
range(a, b)	#a, a + 1, a + 2, ..., b-1
range(a, b, c)	#a, a + c, a + 2c, ..., b-1

x = np.arange(0, 2 * np.pi, 0.02)
x = np.linspace(0, 2 * np.pi, num = 100)	#頭, 尾, 點數(含頭尾)
logspace

1.SVM-支持向量机

其实SVM最开始主要用于分类，在维基百科上的解释，Support Vector Machines are learning models used for classification

SVM = Support Vector Machine 是 支持向量机
SVC = Support Vector Classification就是 支持向量机 用于分类
SVR = Support Vector Regression.就是 支持向量机 用于回归分析

big
https://www.flag.com.tw/VIP/Bonus#class01
Python 幫幫忙！用程式思維解決現實世界問題
集成式學習：Python 實踐

 歡迎下載「集成式學習：Python 實踐！整合全部技術，打造最強模型」一書的範例程式。請先依照書籍內容，回答以下小問題：

請輸入本書 第 1-11 頁，第 1 個 中文字
答案(哪裡找？)：

https://www.flag.com.tw/bk/st/F2387


KNN(K Nearest Neighbor) 最近鄰居法 or K-近鄰算法

K-means K-平均算法

兩者沒關係

MLP multi-layer perceptron 多層感知器的類神經模型


.	點標記
,	逗號標記
o	圓圈標記
v^<>	三角形標記
1~4	三角形標記
s	方形標記
p	五角形標記
*	星號標記
hH	六角形標記
dD	鑽石標記
+x	加和叉標記
|_	直和橫標記
-	實線樣式
--	虛線樣式
-.	點劃線樣式
:	虛線樣式


Python網頁伺服器

python -m http.server 8888

http://127.0.0.1:8888/

try ch14
01-httpServer.py


xampp
https://www.apachefriends.org/zh_tw/download.html


df.shape 這個df有幾列有幾欄
df.columns 這個df的變數資訊
df.index 這個df的列索引資訊
df.info()這個df的詳細資訊
df.describe() 這個df各數值變數的描述統計

df其他常見的函數
df.count()
df.min()
df.max()
df.idxmin()
df.idxmax()
df.quantile(0.1)	10%分位數
df.sum()
df.mean()
df.median()
df.mode()	眾數
df.var()
df.std()
df.mad()	平均絕對偏差
df.skew()	偏度
df.kurt()	峰度





在RGB各區間的分量


            三维2D图

線圖
Axes3D.plot()
散點圖
Axes3D.scatter()
線框圖
Axes3D.plot_wireframe()
曲面圖
Axes3D.plot_surface()
三面圖
Axes3D.plot_trisurf()
等高線圖
Axes3D.contour()
填充輪廓圖
Axes3D.contourf()
多邊形圖
Axes3D.add_collection3d()
條形圖
Axes3D.bar()
顫抖
Axes3D.quiver()
文本
Axes3D.text()
 
分繪


線圖	連線圖
巴圖	橫條圖
柱圖	
點圖	散點圖
箱圖	箱型圖

# ------------------------------------------------------------  # 60個

黑白影像	binary image
灰階影像	gray image
彩色影像	color image

GIF 採交錯圖顯示出現

# ------------------------------------------------------------  # 60個

colorsList = ['red', 'orange', 'yellow', 'green', 'blue', 'cyan', 'purple', 'black']
colorInd = 0
t.color(colorsList[(colorInd)%5]); colorInd += 1

colorsList = ['red', 'orange', 'yellow', 'green', 'blue', 'cyan', 'purple', 'black']
for i in [1,2,3,4,5,6,7]:
    t.color(colorsList[(i-1)%8])

colorsList = ['red', 'orange', 'yellow', 'green', 'blue', 'cyan', 'purple', 'black']
        t.color(colorsList[(i-1)%8])


print("顯示反斜線: " + '\\')
print("顯示單引號: " + '\'');
print("顯示雙引號: " + '\"');
print("顯示16進位數: " + '\u0068')
print("顯示8進位數: " + '\123')
print("顯示倒退一個字元: " + '\b' + "xyz")
print("顯示空字元: " + "xy\0z")
print("雙引號的應用->\n\"跳脫字元的綜合運用\"")

# ------------------------------------------------------------  # 60個
基本用range

for i in range(1, 11): #定義for迴圈

for i in range(11, 21): 

for n in range(0, k, 1):
for i in range(1, 201, 2):

# ------------------------------------------------------------  # 60個

    # Keys are (x, y) tuples of ints, values the character at that
    # position on the canvas:
    canvas = {}

                canvasX = dieLeft + dx
                canvasY = dieTop + dy
                # Note that in dieFace, a list of strings, the x and y
                # are swapped:
                canvas[(canvasX, canvasY)] = dieFace[dy][dx]

    for cy in range(CANVAS_HEIGHT):
        for cx in range(CANVAS_WIDTH):
            print(canvas.get((cx, cy), ' '), end='')
        print()  # Print a newline.

# ------------------------------------------------------------  # 60個

# If this program was run (instead of imported), run the game:
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()  # When Ctrl-C is pressed, end the program.


# If this program was run (instead of imported), run the game:
if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()  # When Ctrl-C is pressed, end the program.

# ------------------------------------------------------------  # 60個

你可使用 os.path 和 os 函式庫，尤其是os.path.join()、os.mkdir() 和os.rename()。

### 20.4.1 ###

create path for zip file
create empty zipfile
for each file
    write into zipfile
    remove original file

# ------------------------------------------------------------  # 60個

#! /usr/bin/env python3 

#數字與英文的對應字典
_1to9dict = {'0': '', '1': 'one', '2': 'two', '3': 'three',  
             '4': 'four','5': 'five', '6': 'six', '7': 'seven',     
             '8': 'eight','9': 'nine'}
_10to19dict = {'0': 'ten', '1': 'eleven', '2': 'twelve',
               '3': 'thirteen', '4': 'fourteen', '5': 'fifteen',
               '6': 'sixteen', '7': 'seventeen', '8': 'eighteen',
               '9': 'nineteen'}
_20to90dict = {'2': 'twenty', '3': 'thirty', '4': 'forty', 
               '5': 'fifty','6': 'sixty', '7': 'seventy',  
               '8': 'eighty', '9': 'ninety'}

def num2words(num_string): 
    if num_string == '0': 
        return'zero'
    if len(num_string) > 2:  
        return "抱歉此程式只能處理0~99的2位整數"
    num_string = '0' + num_string 
 
    tens, ones = num_string[-2], num_string[-1] 

    if tens == '0':    
        return _1to9dict[ones]
    elif tens == '1':  
        return _10to19dict[ones]
    else:              
        return _20to90dict[tens] + ' ' + _1to9dict[ones]

#定義主控函式
def main():                        
    print(num2words(sys.argv[1]))

main() 

# ------------------------------------------------------------  # 60個

import sys

def main():
    # initialze counts
    line_count = 0
    word_count = 0
    char_count = 0
    
    option = None
    params = sys.argv[1:]
    if len(params) > 1:
        # if more than one param, pop the first one as the option
        option = params.pop(0).lower().strip()
    filename = params[0]    # open the file
    with  open(filename) as infile:
        for line in infile:
            line_count += 1
            char_count += len(line)
            words = line.split()
            word_count += len(words)
    
    if option == "-c":
        print("File has {} characters".format(char_count))
    elif option == "-w":
        print("File has {} words".format(word_count))
    elif option == "-l":
        print("File has {} lines".format(line_count))
    else:
        # print the answers using the format() method
        print("File has {0} lines, {1} words, {2} characters".format(
           line_count, word_count, char_count))

if __name__ == '__main__':
    main() 

# ------------------------------------------------------------  # 60個


>>> math.ceil(3.4)
>>> math.ceil(3.4)
>>> math.ceil(3.4)

08.3.4 enumerate function

x = [1, 3, -7, 4, 9, -5, 4]
for i, n in enumerate(x):                               #1
    if n < 0:                                           #2
        print("Found a negative number at index ", i)   #3

08.3.5 zip function 

>>> x = [1, 2, 3, 4]
>>> y = ['a', 'b', 'c']           #A 
>>> z = zip(x, y)
>>> list(z)
[(1, 'a'), (2, 'b'), (3, 'c')]    #B

# ------------------------------------------------------------  # 60個

13.9 Shelving objects

>>> import shelve
>>> book = shelve.open("addresses")

>>> book['flintstone'] = ('fred', '555-1234', '1233 Bedrock Place')
>>> book['rubble'] = ('barney', '555-4321', '1235 Bedrock Place') 


>>> book.close()

>>> import shelve
>>> book = shelve.open("addresses")

>>> book['flintstone']
('fred', '555-1234', '1233 Bedrock Place')




# ------------------------------------------------------------  # 60個


https://github.com/yenlung
https://github.com/packtpublishing/python-deep-learning

05. SVM

前面線性迴歸的結果有點遜, 不過我們可能會覺得那是因為我們使用的方法不夠高級。現在我們來用個高級的 SVM。

支持向量機, 大家都用英文縮寫 SVM 稱呼。是一個用曲線把資料分隔的辦法。在高維度的時候自然就是曲面 (超曲面) 分隔資料的方法。



np檢查兩個陣列是否相等
na1 = np.range
na2 = np.linspace(-5, 5, 1000)
na3 = ....

np.array_equal(clf.labels_, clf.predict(x))
True

list(range(10))

# ------------------------------------------------------------  # 60個



#2-4-2 走訪二維 list
fruits = [
  ['apple', 'red'],
  ['banana', 'yellow'],
  ['guava', 'green'],
  ]

for fruit in fruits:   #第一層 for 迴圈 (走訪 list)
  for item in fruit:    #第二層 for 迴圈 (走訪子 list)
    print(item)


#2-5-3 用 zip() 同時走訪多個 list
index_list = ['a', 'b', 'c', 'd', 'e']
animal_list = ['dog', 'cat', 'monkey', 'bird', 'elephant']
print(list(zip(index_list, animal_list)))


fruits = ['apple', 'peach', 'banana', 'guava', 'papaya']
colors = ['red', 'pink', 'yellow', 'green', 'orange']
for name, color in zip(fruits, colors):
  print(name, 'is', color)

# ------------------------------------------------------------  # 60個

字串格式化：format()
fruits = [
  ['apple', 6],
  ['banana', 2],
  ['guava', 3],
  ]

for name, num in fruits:
  print('{} 有 {} 個'.format(name, num))

for name, num in fruits:
  print(f'{name} 有 {num} 個')

# ------------------------------------------------------------  # 60個

LinearRegression

print('查詢已安裝的 sklearn 版本')
print(sklearn.__version__)
print(sklearn.version.version)

要跳過的關鍵字
print('55')
filename = 'engnews.txt'
with open(filename, "r", encoding="utf-8") as f:
    data = f.read()
special_chars = list("(),.“”")

print(special_chars)
for char in special_chars:
    data = data.replace(char, "")
data = data.split()
print(data)

# ------------------------------------------------------------  # 60個

plt.plot(t, t, 'r--')
plt.plot( t, [2,4,6,8], 'bs')
plt.plot( t, [3,6,9,12], 'g^')
plt.plot( t, [4,8,12,16], 'k:')


# pip install open-python
# pip install opencv-contrib-python

Python 資料科學實戰教本：爬蟲、清理、資料庫、視覺化、探索式分析、機器學習建模，數據工程一次搞定！


Python 刷題鍛鍊班：老手都刷過的50道程式題，求職面試最給力(附 Jupyter Notebook / Python Tutor 範例程式及原作者177分鐘線上教學影片)
作者： Reuven M. Lerner  

https://www.youtube.com/playlist?list=PLA5TE2ITfeXSNSoqvV8u4QZjOqfK1L-_W



plt.title('$ y = sinc(x^2) $') #直接支援LaTeX超棒ㄝㄝ



x = np.arange(0, 10, 0.1)
y = np.exp(x)
plt.plot(x, y)
plt.title("exponential function: $ y = e^x $")
plt.ylim(0, 5000)  # yを0-5000の範囲に限定



xmin, xmax = -np.pi, np.pi
x = np.arange(xmin, xmax, 0.1)
y_sin = np.sin(x)
y_cos = np.cos(x)
plt.plot(x, y_sin)
plt.plot(x, y_cos)
plt.hlines([-1, 1], xmin, xmax, linestyles="dashed")  # y=-1, 1に破線を描画
plt.title(r"$\sin(x)$ and $\cos(x)$")
plt.xlim(xmin, xmax)
plt.ylim(-1.3, 1.3)

# ------------------------------------------------------------  # 60個


def modifySong(songStr):            # 將歌曲的標點符號用空字元取代       
    for ch in songStr:
        if ch in ".,?":
            songStr = songStr.replace(ch,'')
    return songStr                  # 傳回取代結果


def wordCount(songCount):
    songList = songCount.split()    # 將歌曲字串轉成串列
    print("以下是歌曲串列")
    print(songList)
    for wd in songList:
        if wd in mydict:
            mydict[wd] += 1
        else:
            mydict[wd] = 1



mydict = {}                         # 空字典未來儲存單字計數結果

wordCount(song)                     # 執行歌曲單字計數
print("以下是最後執行結果")
print(mydict)                       # 列印字典



import string

    
abc = string.printable[:-3]             # 取消不可列印字元
subText = abc[-3:] + abc[:-3]           # 加密字串字串
encry_dict = dict(zip(subText, abc))    # 建立字典

print(encry_dict)

layer0 TPG

layer3 GUI

# ------------------------------------------------------------  # 60個

        template = (
            '  %r != %r\n'
            '  values differ by more than tol=%r and rel=%r\n'
            '  -> absolute error = %r\n'
            '  -> relative error = %r'
            )
        return template % (first, second, tol, rel, abs_err, rel_err)

# ------------------------------------------------------------  # 60個

字串的方法
.replace()
.reverse()
.sort()
.split()


seq = [333, 555, 888]                # 年度
plt.xticks(seq)                         # 設定x軸刻度


lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc=0)
plt.tick_params(axis='both', labelsize=12, color='red')



seq = [2018, 2019, 2020]                # 年度
plt.xticks(seq)                         # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc='best')

plt.tick_params(axis='both', labelsize=12, color='red')


lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc='upper right')
plt.tick_params(axis='both', labelsize=12, color='red')


seq = [2018, 2019, 2020]                # 年度
plt.xticks(seq)                         # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc='upper left',
           bbox_to_anchor=(1,1))
plt.tick_params(axis='both', labelsize=12, color='red')


seq = [2018, 2019, 2020]                # 年度
plt.xticks(seq)                         # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')
plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc='upper left',
           bbox_to_anchor=(1,1))
plt.tight_layout(pad=7)

plt.tick_params(axis='both', labelsize=12, color='red')


seq = [2018, 2019, 2020]                            # 年度
plt.xticks(seq)                                     # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus])

plt.tick_params(axis='both', labelsize=12, color='red')
#plt.savefig('out20_13.jpg', bbox_inches='tight')    # 存檔

seq = [2018, 2019, 2020]                # 年度
plt.xticks(seq)                         # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus])

plt.tick_params(axis='both', labelsize=12, color='red')



seq = [2018, 2019, 2020]                # 年度
plt.xticks(seq)                         # 設定x軸刻度
lineBenz, = plt.plot(seq, Benz, '-*', label='Benz')
lineBMW, = plt.plot(seq, BMW, '-o', label='BMW')
lineLexus, = plt.plot(seq, Lexus, '-^', label='Lexus')

plt.legend(handles=[lineBenz, lineBMW, lineLexus], loc=6)
plt.tick_params(axis='both', labelsize=12, color='red')



plt.scatter(xpt, ypt1, color=(0, 1, 0)) # 綠色
plt.scatter(xpt, ypt, c=(0, 1, 0))  # 綠色
plt.scatter(xpt, ypt, color='y')

plt.tick_params(axis='both', labelsize=12, color='red')





while True:
    do_something

    yORn = input("是否繼續 ?(y/n) ")            # 詢問是否繼續
    if yORn == 'n' or yORn == 'N':              # 輸入n或N則程式結束
        break
    
with open(fn) as file_Obj:  # 用預設mode=r開啟檔案,傳回檔案物件file_Obj
    data = file_Obj.read()  # 讀取檔案到變數data
    print(data)                 # 輸出變數data相當於輸出檔案





# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個

# 將字串反轉
def reverse_str(s):
    return s[::-1]

# ------------------------------------------------------------  # 60個

# 計算一個字串中指定字符的出現次數
def count_char(s, c):
    count = 0
    for char in s:
        if char == c:
            count += 1
    return count

# ------------------------------------------------------------  # 60個

sigma=0
k = 30
for n in range(0,k,1):
    if n & 1: #如果n是奇數
        sigma += float(-1/(2*n+1))
    else: #如果n是偶數
        sigma += float(1/(2*n+1))
print("PI = %f" %(sigma*4))


print("總銷售業績{},應付獎金：{}".format(e1, e2))

# ------------------------------------------------------------  # 60個


ticks寫法
plt.xticks([-2*np.pi,-np.pi,0, np.pi, 2*np.pi],['-$2\pi$', '-$\pi$','0', '$\pi$', '$2\pi$'])

legend寫法
plt.legend(['sin','cos'],loc=3,fontsize='xx-large',edgecolor='y',facecolor='r')


依次設定兩個串列 / numpy.ndarray
x = np.linspace(-2*np.pi, 2*np.pi, 100)
s, c=np.sin(x), np.cos(x)

# ------------------------------------------------------------  # 60個

# ------------------------------------------------------------  # 60個

OpenCV / PIL 整理 pillow

opencv01

0類 基本顯示類
opencv0	顯示 info
PIL0

1類 不修圖處理類
opencv1	顯示 裁剪 複製 剪貼 縮放 旋轉 鏡像 存檔
PIL1


2類 畫圖類
opencv2	顯示 畫圖

3類 影像處理類
opencv3	顯示 影像處理

4類 Video處理類
資料夾 opencv4_video

8類 其他
opencv8_other

9類 新進
資料夾 opencv9_new	

# ------------------------------------------------------------  # 60個

# Set up the constants:
SUSPECTS = ['DUKE HAUTDOG', 'MAXIMUM POWERS', 'BILL MONOPOLIS', 'SENATOR SCHMEAR', 'MRS. FEATHERTOSS', 'DR. JEAN SPLICER', 'RAFFLES THE CLOWN', 'ESPRESSA TOFFEEPOT', 'CECIL EDGAR VANDERTON']
ITEMS = ['FLASHLIGHT', 'CANDLESTICK', 'RAINBOW FLAG', 'HAMSTER WHEEL', 'ANIME VHS TAPE', 'JAR OF PICKLES', 'ONE COWBOY BOOT', 'CLEAN UNDERPANTS', '5 DOLLAR GIFT CARD']
PLACES = ['ZOO', 'OLD BARN', 'DUCK POND', 'CITY HALL', 'HIPSTER CAFE', 'BOWLING ALLEY', 'VIDEO GAME MUSEUM', 'UNIVERSITY LIBRARY', 'ALBINO ALLIGATOR PIT']
TIME_TO_SOLVE = 300  # 300 seconds (5 minutes) to solve the game.

# First letters and longest length of places are needed for menu display:
PLACE_FIRST_LETTERS = {}
LONGEST_PLACE_NAME_LENGTH = 0
for place in PLACES:
    PLACE_FIRST_LETTERS[place[0]] = place
    if len(place) > LONGEST_PLACE_NAME_LENGTH:
        LONGEST_PLACE_NAME_LENGTH = len(place)

# Basic sanity checks of the constants:
assert len(SUSPECTS) == 9
assert len(ITEMS) == 9
assert len(PLACES) == 9
# First letters must be unique:
assert len(PLACE_FIRST_LETTERS.keys()) == len(PLACES)

# ------------------------------------------------------------  # 60個

print('請輸入密碼 :')
response = input('> ').upper().strip()
  action = input('> ').upper().strip()
print(response)

# ------------------------------------------------------------  # 60個

tk參數最齊全

lblShow = Label(root, text = 'Hello Python!!',
    width = 20, height = 4, fg = 'white', bg = 'gray')


# 設定標籤的顯示文字(text)、背景(bg)和前景(fg)顏色
lbla = Label(root, text = 'Gray', bg = 'gray',
        fg = 'white').pack(side = 'right')#加入版面

lblb = Label(root, text = 'Yellow',
        bg = 'yellow', fg = 'gray').pack(
        side = 'right', padx = 5, pady = 10)

lblc = Label(root, text = 'Orange', bg = 'orange', fg = 'gray').pack(side = 'right')


# 設定標籤的顯示文字(text)、背景(bg)和前景(fg)顏色
lbla = Label(root, text = 'Gray', bg = 'gray', fg = 'white').pack()#加入版面

lblb = Label(root, text = 'Yellow', bg = 'yellow', fg = 'gray').pack()

lblc = Label(root, text = 'Orange', bg = 'orange', fg = 'gray').pack()


photo = PhotoImage(file = '001.png')#建立圖片

#標籤 - bg 設背景色
t1 = Label(wnd, text = 'Hello\n Python', bg = '#78A', 
    fg = '#FF0', relief = 'groove', bd = 2, 
    width = 15, height = 3, justify = 'right')

t2 = Label(wnd, text = '世界', width = 6, height = 3,
    relief = RIDGE, bg = 'pink', font = ('標楷體', 16))

#在第3個標籤載入圖片
t3 = Label(wnd, image = photo, relief = 'sunken',
    bd = 5, width = 180, height = 150)

t1.grid(row = 0, column = 0)
t2.grid(row = 0, column = 1)
t3.grid(columnspan = 2)

# ------------------------------------------------------------  # 60個

with open(filename, encoding='utf-8-sig') as file_Obj: # utf-8-sig

指定 ZIP 檔名的編碼方式
・cp932　…日文
・cp950　…繁體中文
・cp936　…簡體中文
・cp874　…泰文
・utf-8  　…UTF-8

GB2312是中国规定的汉字编码，也可以说是简体中文的字符集编码

GBK 是 GB2312的扩展 ,除了兼容GB2312外，它还能显示繁体中文，还有日文的假名

cp936：中文本地系统是Windows中的cmd，默认codepage是CP936，cp936就是指系统里第936号编码格式，即GB2312的编码。
(当然有其它编码格式：cp950 繁体中文、cp932 日语、cp1250 中欧语言。。。)

Unicode是国际组织制定的可以容纳世界上所有文字和符号的字符编码方案。UTF-8、UTF-16、UTF-32都是将数字转换到程序数据的编码方案。

UTF-8 （8-bit Unicode Transformation Format）是最流行的一种对 Unicode 进行传播和存储的编码方式。它用不同的 bytes 来表示每一个代码点。ASCII 字符每个只需要用一个 byte ，与 ASCII 的编码是一样的。所以说 ASCII 是 UTF-8 的一个子集。

chardet模块

 chardet是一个非常优秀的编码识别模块。

通过pip 安装：

>pip install chardet

import this

#網頁連線https://xkcd.com/353/
import antigravity

# ------------------------------------------------------------  # 60個

----------------tkinter ST tktk----------------




----------------tkinter SP tktk----------------

python_install_faq.txt

1. python IDLE, anaconda, thonny
2. pip install
3. 處理模組不能使用問題
  1. 特殊版本安裝法
  2. 特殊安裝法
  3. 修改程式
  4. 修改模組

目前 sugar 的 python 版本

C:\Users\070601\Desktop>python --version
Python 3.11.2

---------------- Python PIP 使用 requirements.txt 管理套件相依性 ----------------

如何使用 pip 一次安裝多個套件
將安裝過的套件建立成 requirements.txt 套件清單：
pip freeze > requirements_sugar.txt

安裝 requirements.txt 內的套件清單：

pip install -r requirements.txt

安裝又更新所有套件
pip install -U -r requirements.txt

----------------安裝 反安裝 更新----------------

更新pip程式
python.exe -m pip install --upgrade pip

更新套件
pip install package_name --upgrade

指定安裝版本
pip install package_name==2.0.2

指定版本安裝套件

pip install urllib3==1.26.6

python -m pip install SomePackage==1.0.4    # 明確版本
python -m pip install "SomePackage>=1.0.4"  # 最小版本

C:\Users\david>python -m pip install -U scipy==1.9.1
C:\Users\david>python -m pip install -U scikit-image==0.19.3
C:\Users\david>python -m pip install -U scikit-learn==1.1.1

更新套件
pip install -U XXXXXXX

pip install xlrd==1.2.0

C:\Users\070601>pip install xlrd==1.2.0
Collecting xlrd==1.2.0
Uninstalling xlrd-2.0.1:
Successfully uninstalled xlrd-2.0.1
Successfully installed xlrd-1.2.0

----------------list----------------

列出所安裝的模組
    可以使用list列出所安裝的模組，如果使用’-o’可列出有新版本的模組。
pip list		# 列出安裝的模組
pip list –o    # 列出有新版本的模組
E-5：安裝更新版模組
未來如果有更新版，可用下列方式更新至最新版模組。
pip install -U 模組名稱			# 更新至最新版模組

pip show sklearn命令查看sklearn包的路径

使用 SimpleGUICS2Pygame 替換 simplegui

C:\Users\070601>pip install SimpleGUICS2Pygame
pip install SimpleGUICS2Pygame
pip install SimpleGUICS2Pygame --upgrade  # 更新套件

python -m pip install SimpleGUICS2Pygame --user --upgrade  # 更新套件

# ------------------------------------------------------------  # 60個

import simplegui

改成
import SimpleGUICS2Pygame.simpleguics2pygame as simplegui


刪除模組
    安裝了模組之後，若是想刪除可以使用uninstall，例如：若是想刪除basemap，可以使用下列指令。
    pip uninstall basemap

pip list	#看目前已經安裝的套件

把所有要安裝的套件條列式的寫在一張txt檔案裡面

beautifulsoup4
requests
html5lib
matplotlib
selenium
jieba
Pillow==4.0.0

再來使用以下指令一次安裝所有套件:
$ pip install -r [txt_file_name]

安裝pySimpleGUI
	C:\Users\user>pip install pysimplegui

安裝pySerial
	C:\Users\user>pip install pyserial

C:\Users\david>pip install pillow
Collecting pillow

#PIL：Python Imaging Library
安裝Pillow
>pip install pillow

----------------pypy python test ST 安裝與升級 pip----------------

Python的套件管理程式	PIP

python -m pip install -U matplotlib	//Windows
pip install -U matplotlib		//Linux

在Windows下安裝Python套件:
用windows command line安裝 BeautifulSoup
C:\Users\david>pip3 install beautifulsoup4

windows command line下:

>pip list	//查看目前有安裝的Python套件
>pip3 install matplotlib	//安裝matplotlib

升級pip
python -m pip install -U pip
python -m pip install -U matplotlib
C:\Users\david>python -m pip install -U pip
安装 matplotlib 库：
C:\Users\david>python -m pip install -U matplotlib

重裝Pillow套件
pip uninstall PIL
pip uninstall Pillow
pip install Pillow

C:\Users\david\AppData\Local\Programs\Python\Python38-32>python.exe -m pip install opencv-python

pip : the package installer for Python

# ------------------------------------------------------------  # 60個

安裝 python-3.7.7.exe


C:\Users\david>python --version
Python 3.7.7


C:\Users\david>pip --version
C:\Users\david>pip3 --version

安裝 matplotlib
C:\Users\david>pip install matplotlib

安裝 requests
C:\Users\david>pip install requests
C:\Users\david>pip install BeautifulSoup	有問題 kilo/sugar不可用
C:\Users\david>pip install beautifulsoup4	 kilo/sugar 可用
C:\Users\david>pip install opencv-python

sugar 的 python 的位置

C:\Users\070601\AppData\Local\Programs\Python\Python311>python

Python 3.11.2 (tags/v3.11.2:878ead1, Feb  7 2023, 16:38:35) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.

sugar 的 pip 的位置

C:\Users\070601\AppData\Local\Programs\Python\Python311\Scripts>pip --version
pip 22.3.1 from C:\Users\070601\AppData\Local\Programs\Python\Python311\Lib\site-packages\pip (python 3.11)

sugar 安裝 matplotlib
C:\Users\070601\AppData\Local\Programs\Python\Python311\Scripts>pip install matplotlib

sugar 安裝 serial
C:\Users\070601\AppData\Local\Programs\Python\Python311\Scripts>pip install serial

sugar 安裝 PySimpleGUI

sugar 安裝 requests
C:\Users\070601\AppData\Local\Programs\Python\Python311\Scripts>pip install requests

pip install flask

pip install plotly

以 Python Imaging Library 進行影像資料處理
需先 pip install pillow

C:\Users\070601\AppData\Local\Programs\Python\Python311\Scripts>pip install lxml



ModuleNotFoundError: No module named matplotlib 问题解决方案
解决方案：
打开cmd ,切换到python的安装路径下，然后输入：python -m pip install matplotlib  
稍等片刻，成功！
C:\Users\david\AppData\Local\Programs\Python\Python38-32>
C:\Users\david\AppData\Local\Programs\Python\Python38-32>python -m pip install matplotlib

# ------------------------------------------------------------  # 60個

C:\Users\070601>pip show scikit-learn
C:\Users\070601>pip show pytube
C:\Users\070601>python --version
C:\Users\070601>pip --version


也可以針對特定套件顯示更詳細的套件資訊
pip show <package-name>
pip show pytube

檢查所有套件有無更新版本
pip list --outdated
pip list --outdated  # 可以列出所有過期套件

安裝opencv
pip install opencv-python

pip install pytube3
pip install jupyter



本地安裝套件

下載 XXXX.whl
pip install XXXX.whl


pip install "scikit_learn==0.22.2.post1"

pip show scikit-learn

pip install scikit-learn scipy matplotlib numpy
pip install scikit-learn scipy matplotlib numpy

#alternative if you get permissions error
pip install scikit-learn scipy matplotlib numpy --user





本書各章pip安裝的套件清單

第9章: Python 3.9
pip install pywin32==303
第10章: Python 3.9
pip install opencv-python==4.5.4.60
pip install imutils==0.5.4
第12章: Python 3.9
pip install mediapipe==0.8.9.1
pip install cvzone==1.5.3
pip install <下載的Dlib的.whl檔>
pip install face-recognition==1.3.0
第15章: Python 3.9
pip install https://github.com/google-coral/pycoral/releases/download/v2.0.0/tflite_runtime-2.5.0.post1-cp39-cp39-win_amd64.whl
pip install pytesseract==0.3.8
第16章: Python 3.9
pip install torch==1.10.2
pip install torchvision==0.11.3
pip install torchaudio==0.10.2




pip install 套件名稱

pip uninstall 想移除的套件名稱

pip show 想查詢的套件名稱


pip list


pip語法

pip uninstall keras -y
pip uninstall keras-nightly -y
pip uninstall keras-Preprocessing -y
pip uninstall keras-vis -y
pip uninstall tensorflow -y
pip uninstall h5py -y

pip install tensorflow==1.13.1
pip install keras==2.0.8
pip install h5py==2.10.0

更新套件
pip install 套件名 -U



# 一次安裝多個，並指定版本

pip install cython pillow>=7.0.0 numpy>=1.18.1 opencv-python>=4.1.2 torch>=1.9.0 --extra-index-url https://download.pytorch.org/whl/cpu torchvision>=0.10.0 --extra-index-url https://download.pytorch.org/whl/cpu pytest==7.1.3 tqdm==4.64.1 scipy>=1.7.3 matplotlib>=3.4.3 mock==4.0.3

pip install 
cython pillow>=7.0.0
numpy>=1.18.1
opencv-python>=4.1.2
torch>=1.9.0 --extra-index-url https://download.pytorch.org/whl/cpu
torchvision>=0.10.0 --extra-index-url https://download.pytorch.org/whl/cpu
pytest==7.1.3
tqdm==4.64.1
scipy>=1.7.3
matplotlib>=3.4.3
mock==4.0.3

6060
# ------------------------------------------------------------  # 60個
3030
# ------------------------------  # 30個

6060
print("------------------------------------------------------------")  # 60個
3030
print("------------------------------")  # 30個

用兩連線分隔主題
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

用半連線分隔主題內之分支
print("------------------------------")  # 30個

