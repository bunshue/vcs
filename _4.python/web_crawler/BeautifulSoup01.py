"""
Python 測試 BeautifulSoup
解讀 本地 / 遠端 網頁資料, 都是使用 html.parser 解析器

以BeautifulSoup套件進行網頁解析
1. 展開的html text成string
2. 本地html檔案
3. 網頁資料

共同抽出
print(soup.prettify())  # prettify()這個函數可以將DOM tree以比較美觀的方式印出。
print(soup.prettify())  # 把排版後的 html 印出來
print("列印BeautifulSoup物件資料型態 ", type(soup))
print("取得網頁內容 :", soup.text)

# 尋找指定標籤find()、find_all()
# find_all()定位符合標籤的全部節點，回傳的是一個列表。
# select()其實就是使用CSS選擇器語法的find_all()

# 用.取
# 用find找一個 用find_all找全部
# 用select全選
"""

print("------------------------------------------------------------")  # 60個

# 共同
import os
import sys
import time
import math
import random

# import datetime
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
print(time.ctime())
print("------------------------------------------------------------")  # 60個

import re
import csv
import ssl
import json
import requests
import urllib
import urllib.parse
from bs4 import BeautifulSoup
from bs4.element import NavigableString
from datetime import datetime
from urllib.request import urlopen


def read_local_html_file(html_filename):
    # 讀取本地檔案
    fp = open(html_filename, "r", encoding="utf8")
    string_html_data = fp.read()
    fp.close()
    return string_html_data


def get_html_data1(url):
    # print("取得網頁資料 :", url)
    html_data = requests.get(url)  # 用 requests 的 get 方法把網頁抓下來
    html_data.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception

    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if html_data.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url :", html_data.url)
        return None
    else:
        return html_data


def get_soup_from_url(url):
    html_data = get_html_data1(url)
    if html_data == None:
        print("無法取得網頁資料")
        sys.exit()  # 立刻退出程式

    html_data.encoding = "UTF-8"  # 或是 unicode 也可, 指定編碼方式
    soup = BeautifulSoup(html_data.text, "html.parser")  # 解析原始碼
    # soup = BeautifulSoup(html_data.text, "lxml") # 指定 lxml 作為解析器
    # pprint.pprint(html_data.text)
    # print("網頁標題 :", soup.title)  # 用來檢查是否有抓到正確的資料
    return soup


def save_html_file(url):
    html_data = requests.get(url)  # 使用 GET 對檔案連結發出請求
    print("取出路徑中的檔案名稱 :", os.path.basename(url))
    filename = "download_foldername/tmp_" + os.path.basename(url)
    filename = filename + ".html"
    with open(filename, "wb") as fp:
        fp.write(html_data.content)  # 將html_data.content二進位內容寫入為本地檔案
    print("存檔檔案 :", filename)


headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}

cookies = {"over18": "1"}


def show_bs4_data(cc):
    # print(type(cc))
    length = len(cc)
    cnt = 0
    if length <= 5:
        print("共 :", len(cc), "個, 分別是 :")
    else:
        print("共 :", len(cc), "個, 看前5個 :")
    for _ in cc:
        print("全部 :", _)
        print("內容 :", _.text)
        # print(_.getText()) same
        print("---------------")  # 15個
        cnt += 1
        if cnt > 4:
            break


def show_bs4_img_data(cc):
    # print(type(cc))
    print("共 :", len(imglist), "個, 分別是 :")
    for img in imglist:
        img_url = img["src"]  # = img.get("src")
        # print("全部 :", img)
        # print("網址 :", img_url)
        if img_url.startswith("http"):
            print("遠端檔案 :", img_url)
        else:
            print("本地檔案 :", img_url)
        if ".jpg" in img_url or ".png" in img_url:
            # print(img_url)
            pass
        print("---------------")  # 15個


# 下載指定網址上的檔案
def download_file(img_url):
    filename = os.path.basename(img_url)  # 從圖片網址取出檔案名
    print("filename :", filename)
    img_filename = download_foldername + "/" + filename
    print("img_filename :", img_filename)
    img_filename = os.path.join(download_foldername, filename)
    print("本地檔案 :", img_filename)
    html_data = requests.get(img_url)
    fp = open(img_filename, "wb")  # 指定開啟檔案路徑
    fp.write(html_data.content)  # 將html_data.content二進位內容寫入為本地檔案
    fp.close()


# 建立 images 目錄儲存圖片, 如果沒有此資料夾就建立
download_foldername = "tmp_download_folder"
if not os.path.exists(download_foldername):
    os.mkdir(download_foldername)

# 以標題建立目錄儲存圖片
# download_foldername = title + "/"

# import shutil
# shutil.rmtree(download_foldername)

print("------------------------------------------------------------")  # 60個
print("讀取本地html ST")
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 讀取本地 html 1")

string_html_data = """
<html>
</html>
"""

# 讀取本地檔案
html_filename = "data/my_html_01.html"
string_html_data = read_local_html_file(html_filename)

soup = BeautifulSoup(string_html_data, "html.parser")

print("------------------------------")  # 30個

print("找全部 soup.find_all()")

print("找全部的粗體<b> 標題<title> 段落<p> 超連結<a>")
cc = soup.find_all("b")  # 取得 全部 <b></b>
cc = soup.find_all("title")  # 找全部的標題<title>
cc = soup.find_all("p")  # 找全部的段落<p>
# cc = soup.find_all("ul")
# cc = soup.find_all("a")  # 找全部的超連結<a>
# cc = soup.find_all("p", limit=5)  # 找全部的段落<p> + 條件

show_bs4_data(cc)

print("------------------------------")  # 30個

print("多重取得 超連結<a> + 段落<p> ")
cc = soup.find_all(["a", "p"])  # 多重取得, 找全部的 超連結<a> 或 段落<p>

show_bs4_data(cc)

print("------------------------------")  # 30個

print("抓取一個網頁的所有圖片連結網址, 找所有圖片img")
imglist = soup("img")  # 找全部的影像<img>
print("全部的影像<img>, 共 :", len(imglist), "個")

for img in imglist:
    # many
    continue
    print("全部 :", img)
    # src = img.get("src")
    # href = img.get("href")

    print("標籤屬性 :", img.attrs)
    print("圖片網址 :", img.get("src"))
    print("width屬性 :", img.get("width"))
    print("has屬性 :", img.has_attr("href"))
    # print("alt屬性: ", img["alt"])
    if img.has_attr("href") == True:
        url = img.get("href")
        print("AAAAAA :", url)
    print("---------------")  # 15個

print("------------------------------")  # 30個

""" 存圖的
print("找全部的影像<img>")
imglist = soup.find_all("img")  # 找全部的圖片<img>,  取得 全部 <img></img>

for img in imglist:
    img_url = img["src"]  # = img.get("src")
    print("網址 :", img_url)
    if "http" in img_url:
        download_file(img_url)  # 下載指定網址上的檔案

print("找全部的影像<img>")
imglist = soup.find_all("img")  # 取得 全部 <img></img>
print("共 :", len(imglist), "個, 分別是 :")

for img in imglist:
    # print("全部 :", img)
    img_url = img["src"]  # = img.get("src")

    # 方法一
    print("網址 :", img_url)
    filename = os.path.basename(img_url)  # 從圖片網址取出檔案名
    img_filename = download_foldername + "/" + "aaaa " + filename  # 取出路徑中的檔案名稱
    print("本地檔案 :", img_filename)
    print("img_filename :", img_filename)
    with open(img_filename, "wb") as fp:  # 將圖片開啟為二進位格式
        img_data = urllib.request.urlopen(img_url).read()
        fp.write(img_data)

    # 方法二
    print("網址 :", img_url)
    download_file(img_url)  # 下載指定網址上的檔案

    print("---------------")  # 15個

print("------------------------------")  # 30個

print("下載網頁中的所有圖片")

# 用find找
print("找全部的影像<img>")
imglist = soup.find_all("img")  # 取得 全部 <img></img>
print("共 :", len(imglist), "個, 分別是 :")

for img in imglist:
    print("---------------")  # 15個
    # print("全部 :", img)
    img_url = img["src"]  # = img.get("src")
    print("網址 :", img_url)
    if img_url != None:
        filename = os.path.basename(img_url)  # 從圖片網址取出檔案名
        print("filename :", filename)

        img_filename = os.path.join(download_foldername, filename)
        print("本地檔案 :", img_filename)

        img_data = urlopen(img_url)
        with open(img_filename, "wb") as fp:
            fp.write(img_data.read())
"""
print("------------------------------")  # 30個

print("找全部的超連結<a> find_all")
cc = soup.find_all("a")  # 找全部的超連結<a>
show_bs4_data(cc)

print("---------------")  # 15個

# 用find_all找 + 條件

print("找全部的超連結<a> +  條件")
cc = soup.find_all("a", {"class": "red"})
show_bs4_data(cc)

print("---------------")  # 15個

print("找出內容字串為 Google 的 標籤 超連結<a>")
cc = soup.find_all("a", string="Google")
show_bs4_data(cc)

print("---------------")  # 15個

print("找全部的超連結<a> find_all")
cc = soup.find_all("a")  # 找全部的超連結<a>, 取得 全部 <a></a>
print("共 :", len(cc), "個, 分別是 :")
cnt = 0
for _ in cc:
    print("全部 :", _)
    print("內容 :", _.text)
    href = _.get("href")  # 讀取 href 屬性內容
    # 判斷內容是否為非 None，並且開頭文字是 https://
    if href != None and href.startswith("https://"):
        print("取得資料 :", href)
    if "http" in _["href"]:
        print("aa :", _["href"])
    if href != None:
        print("bb :", _["href"])
        if ".jpg" in _["href"]:
            print("cc :", _["href"])
    cnt += 1
    if cnt > 4:
        break

print("------------------------------------------------------------")  # 60個

# soup 直接找所有標籤 "img" "a"

cc = soup("img")  # 找全部的影像<img>

cc = soup("a", limit=5)  # 找全部的超連結<a> + 條件

print("找全部的超連結<a>")
cc = soup("a")  # 找全部的超連結<a>

print("共找到", len(cc), "個連結")

for tag in cc:
    continue  # many
    print(tag.get("href"))
    print("URL網址: ", tag.get("href"))
    print("標籤內容: ", tag.text)
    # print("target屬性: ", tag["target"])
    print("標籤名稱 :", tag.name)
    print("標籤內容 :", tag)
    print("標籤內容 :", tag.text)
    print("標籤內容 :", tag.string)
    # print("標籤內容 :", tag.b.string)
    print("URL網址 :", tag.get("href"))
    print("---------------")  # 15個

print("------------------------------")  # 30個

print("找超連結<a> + 條件 yahoo :")
cc = soup.find("a", {"href": "https://tw.yahoo.com/"})
print("全部 :", cc)
print("內容 :", cc.text)

print("找超連結<a> + 條件 google :")
cc = soup.find("a", {"href": "https://www.google.com/"})
print("全部 :", cc)
print("內容 :", cc.text)

print("找超連結<a> + 條件 + 唯一識別碼(id)")
cc = soup.find("a", {"id": "link1"})
print("全部 :", cc)
print("內容 :", cc.text)
print(cc.get("href"))
print(cc["href"])

print("找超連結<a> + 條件")
cc = soup.find("a", {"target": "_blank"})
print("全部 :", cc)
print("內容 :", cc.text)

print("---------------")  # 15個

print("找下一個超連結<a>")
tag_a = soup.find("a")  # 只能找全部的第一個超連結<a>
print("全部 :", tag_a)
print("內容 :", tag_a.text)

print("找下一個超連結<a>")
tag_a = soup.find("a")  # 只能找全部的第一個超連結<a>
print("全部 :", tag_a)
print("內容 :", tag_a.text)
print("內容 :", tag_a.string)

print("找下一個超連結<a>")
print(soup.find("a").get_text())  # 輸出第一個 a tag 的內容
print(soup.find("a")["href"])  # 輸出第一個 a tag 的 href 屬性內容

print("找下一個超連結<a>")
tag_a = soup.find("a")  # 只能找全部的第一個超連結<a>
print("全部 :", tag_a)
print("內容 :", tag_a.text)

print("------------------------------")  # 30個
# 用find找
# 1. 找下一個 + 條件
# 2. 找全部的 + 條件

print("找下一個段落<p>")
print(soup.find("p"))  # 只能找全部的第一個段落<p>

cc = soup.find(name="p")
# 等同於
cc = soup.find("p")  # 只能找全部的第一個段落<p>

print("找下一個段落<p> + 條件 + 唯一識別碼(id)")
cc = soup.find("p", {"id": "p2", "class": "red"})
print(cc)

print("找下一個段落<p> + 條件 + 唯一識別碼(id)")
cc = soup.find("p", id="p2", class_="red")
print(cc)

# <p>全部 : <p class="question"><a href="http://example.com/google">第1個問題 google</a></p>
# <a>全部 :                     <a href="http://example.com/google">第1個問題 google</a>
# 其實 <p>和<a>的內容都是一樣的, 是 <p>包含了<a>

print("找下一個段落<p>")
tag_p = soup.find("p")  # 只能找全部的第一個段落<p>
print("全部 :", tag_p)
print("內容 :", tag_p.text)

print("呼叫多次find()方法")

print("段落<p>內有連結<a>")
tag_p = soup.find("p")  # 只能找全部的第一個段落<p>
print("全部 :", tag_p)

print("段落<p>內找連結<a>")
tag_a = tag_p.find("a")
print("全部 :", tag_a)
# print("內容 :", tag_p.a.text)
# print("內容 :", tag_a.text)

print("------------------------------")  # 30個

# 用find找
print("找下一個標題<h3>")
h3 = soup.find("h3")
print("全部 :", h3)  # 印出整行資料
print("內容 :", h3.text)  # 只印出text部分
print("內容 :", h3.string)
print("內容 :", h3.getText())

# 取得文字, 定位到指定的節點後，可以使用text或string取得文字，或者也可以用getText()

print("尋找符合標籤的第一個節點 find by class")
# 使用class屬性定位，但因為在Python中已經有class保留字了，所以改用class_

print("找下一個內容分區元素<div> + 條件")
cc = soup.find("div", class_="content")
print("共 :", len(cc), "個, 分別是 :")
for _ in cc:
    print("全部 :", _)
    print("內容 :", _.text)
    print("---------------")  # 15個

print("------------------------------")  # 30個

print("找下一個標題<h3> + 條件, 用id屬性定位 + 唯一識別碼(id)")

search_pattern = soup.select_one("h3#search_pattern")
print("共 :", len(search_pattern), "個")
print("h3#search_pattern :", search_pattern)  # 印出整行資料
print("h3#search_pattern :", search_pattern.text)  # 只印出text部分

search_pattern = soup.find("h3", id="search_pattern")
print("共 :", len(search_pattern), "個")
print("取得h3 search_pattern :", search_pattern)  # 印出整行資料
print("取得h3 search_pattern :", search_pattern.text)  # 只印出text部分

print("---------------")  # 15個

print("找下一個標題<h3> + 條件, 用id屬性定位 + 唯一識別碼(id)")
search_pattern = soup.find("h3", id="search_pattern")
print("共 :", len(search_pattern), "個")
print(search_pattern)

print("---------------")  # 15個

# 尋找parent和sibling

print(search_pattern.find_previous_sibling())
print(search_pattern.find_next_sibling())
print(search_pattern.find_parent())

# 用select_one
# select_one()使用CSS選擇器的語法來定位節點
h3 = soup.select_one("h3")
print(h3)
print("取得<h3>??</h3> :", h3)  # 印出整行資料
print("取得<h3>??</h3> :", h3.text)  # 只印出text部分

print("---------------")  # 15個

print("用select選全部標題<h2>")
tag = soup.select_one("h2")
print("h2 :", tag.text)

tag1 = soup.select_one("#q2")
tag2 = tag1.select_one("b")
# print("b :", tag2.text)

print("---------------")  # 15個

print("找全部的內容分區元素<div> + 條件")
print(soup.find_all("div", id="link1"))  # 搜尋所有 id 為 logo 的 div  # 唯一識別碼(id)

print("------------------------------")  # 30個

print("找全部的內容分區元素<div>")
divs = soup.find_all("div")  # 取得 全部 <div></div>
print(divs[1])  # 取得搜尋到的第二個項目 ( 第一個為 divs[0] )

print("------------------------------")  # 30個

# 從搜尋到的項目裡，尋找父節點裡全部的 li
print(divs[1].find_parent().find_all("li"))  # 取得 全部 <li></li>

print("------------------------------")  # 30個

# 從搜尋到的項目裡，尋找父節點裡所有 li 的第三個項目，找到他後方同層的所有 li
print(divs[1].find_parent().find_all("li")[2].find_next_siblings())

print("------------------------------")  # 30個

# 從搜尋到的項目裡，尋找父節點裡所有 li 的第三個項目，找到他前方同層的所有 li
print(divs[1].find_parent().find_all("li")[2].find_previous_siblings())

print("------------------------------------------------------------")  # 60個
print("用select選 ST")
print("------------------------------------------------------------")  # 60個

print("用select選 標籤")

print("用select選全部標題<h3>")
cc = soup.select("h3")  # 選全部的h3標籤
print("h3:", cc)  # 選全部的h3標籤

print("用select選 #id")

cc = soup.select("#p1")  # 選全部<#p1>

cc = soup.select("#logo")  # 搜尋 id 為 logo 的 tag 內容

cc = soup.select("#station2")  # ←查詢所有 id 為 "station2" 的標籤

# 唯一識別碼(id)
print("找 id = footer")  # 15個
print("找標籤 id='footer'")
cc = soup.select("#footer")
for _ in cc:
    print("全部 :", _)
    print("內容 :", _.text)

print("找標籤 id='footer', 裡面的超連結<a>")
print(soup.select("#footer a"))

print("找標籤 id='footer', 裡面的超連結<a> 第0個")
print(soup.select("#footer a")[0])

print("找標籤 id='footer', 裡面的超連結<a> 第0個 的 href")
print(soup.select("#footer a")[0]["href"])

# 選兩層 div img
print(soup.select("div img")[0]["src"])  # http://example.com/three.jpg

print("------------------------------")  # 30個

# 用select選
cc = soup.select("#author")
tag = cc[0]

print("串列長度     = ", len(cc))  # 列印串列長度
print("元素資料型態 = ", type(tag))  # 列印元素資料型態
print("元素內容     = ", tag.getText())  # 列印元素內容
print("列出串列元素的資料型態    = ", type(tag))
print(tag)
print("列出str()轉換過的資料型態 = ", type(str(tag)))
print(str(tag))
print("標籤屬性 :", str(tag.attrs))

print("------------------------------")  # 30個

tag_div = soup.select("#q1 ~ .survey")
for item in tag_div:
    print(item.p.a.text)

print("---------------")  # 15個

tag_div = soup.select("#q1 + .survey")
for item in tag_div:
    print(item.p.a.text)

print("------------------------------")  # 30個

# 搜尋class和id屬性值的標籤
tag_div = soup.select("#q1")
print(tag_div[0].p.a.text)

cc = soup.select("span#email")
print(cc[0].text)

tag_div = soup.select("#q1, #q2")  # 多個id屬性
for item in tag_div:
    print(item.p.a.text)

print("------------------------------")  # 30個

# 用select選, 有點 尋找class="xxxxxx"

cc = soup.select(".response")  # 有點 尋找class="response"

show_bs4_data(cc)

cc = soup.select(".red")  # 有點 尋找class="red"

show_bs4_data(cc)

print("有點 尋找class='question'")
tag_p = soup.select(".question")  # 有點 尋找class="question"
for item in tag_p:
    print(item.text)

print("---------------")  # 15個

print("尋找class~='selected'")
cc = soup.select("[class~=selected]")
for item in cc:
    print(item.text)

print("------------------------------")  # 30個

cc = soup.select(".pk")  # 有點 尋找class="pk"
print(".pk:", cc)  # ←查詢所有 class 為 "pk" 的標籤,  # 有點 尋找class="pk"
print("---------------")  # 15個
cc = soup.select("h3.bk")
print("h3.bk", cc)  # ←查詢所有 class 為 "bk" 的 h3 標籤
print("---------------")  # 15個
cc = soup.select("#main button .pk")
print(cc)
print("---------------")  # 15個
cc = soup.select("#main button .pk")[1].text
print(cc)

print("------------------------------")  # 30個

# 用select選

print("取得超連結")
cc = soup.select("#link1")  # id="link1"  唯一識別碼(id)

print("共 :", len(cc), "個, 分別是 :")
for _ in cc:
    print("取得link1 text :", _.text)  # 只印出text部分
    print("取得link1 get :", _.get("href"))
    print("取得link1 href :", _["href"])
    print("---------------")  # 15個

# 選兩層 div img
print(soup.select("div img")[0]["src"])  # http://example.com/three.jpg

print("取得圖片超連結")
cc = soup.select("div img")  # 選兩層 div img
for _ in cc:
    print("取得div img :", _["src"])
    print("---------------")  # 15個

print("------------------------------")  # 30個

# 用select
print("多重條件選擇 div+div+p")
# 選三層 div div p
cc = soup.select("div div p")  # 尋找 div 標籤裡面的 div 標籤裡面的 p 標籤 三者都要符合的抓出來

show_bs4_data(cc)

print("------------------------------")  # 30個

# 用select 全選

print("用select選全部標題<title>")
cc = soup.select("title")  # 選全部的標題<title>

show_bs4_data(cc)

print("---------------")  # 15個

print("用select選全部段落<p>")
cc = soup.select("p")  # 選全部的段落<p>
print("含<p>標籤的串列長度 = ", len(cc))

show_bs4_data(cc)

print("------------------------------")  # 30個

# 用select選

print("取得網頁中圖片的位址")
print("用select選全部圖片<img>")

cc = soup.select("img")  # 選全部的圖片<img>
print("共 :", len(cc), "個, 分別是 :")

cnt = 0
for _ in cc:
    print("全部 :", _)  # 全部
    # print("內容 :", _.text)
    # print("內容 :", _.string)
    print(_.get("src"))
    # print(_.get("href"))
    # print(_["src"])
    print("---------------")  # 15個
    cnt += 1
    if cnt > 4:
        break

print("------------------------------")  # 30個

# 搜尋<title>標籤, 和<div>標籤下的所有<a>標籤
# 選三層 html head title
tag_title = soup.select("html head title")  # 選全部的<html><head><title>
print(tag_title[0].text)

# 選三層 body div a
cc = soup.select("body div a")
cnt = 0
for _ in cc:
    print(_)
    print(_["href"])
    print("---------------")  # 15個
    cnt += 1
    if cnt > 4:
        break

print("------------------------------")  # 30個

# 搜尋指定標籤下的直接子標籤
cc = soup.select("p > a")
for _ in cc:
    print(_["href"])

cc = soup.select("ul > li:nth-of-type(2)")
for _ in cc:
    print(_.text.replace("\n", ""))

cc = soup.select("div > #email")
for _ in cc:
    print(_.prettify())  # pretty打印

print("------------------------------")  # 30個


print("------------------------------------------------------------")  # 60個
print("用select選 SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 re 搭配搜尋 ST")
print("------------------------------------------------------------")  # 60個

print("用 re 搭配搜尋")

print("搜尋網頁中的 jpg圖片連結")
regex = re.compile(".*\.jpg")

print("找全部的影像<img> + 條件")
imglist = soup.find_all("img", {"src": regex})

show_bs4_img_data(imglist)

print("------------------------------")  # 30個

print("搜尋網頁中的 e-mail")
emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", string_html_data)
for email in emails:
    print(email)

print("搜尋網頁中的 價格")

# 價格  # 有點 尋找class="price"
price = re.findall(r"[\d]+", soup.select(".price")[0].text)[0]
print(price)

print("------------------------------")  # 30個

# 正規表達式搜尋文字內容
regexp = re.compile("男-")
tag_str = soup.find(string=regexp)
print("tag_str")
print(tag_str)

regexp = re.compile("\w+-")  # 字元+-
tag_list = soup.find_all(string=regexp)
print("tag_list")
print(tag_list)

# 使用正規表達式搜尋電子郵件地址
email_regexp = re.compile("\w+@\w+\.\w+")
tag_str = soup.find(string=email_regexp)
print("tag_str")
print(tag_str)
print("---------------")  # 15個
tag_list = soup.find_all(string=email_regexp)
print("tag_list")
print(tag_list)

# 使用正規表達式搜尋URL網址
url_regexp = re.compile("^http:")
tag_href = soup.find(href=url_regexp)

print("tag_href")
print(tag_href)
print("---------------")  # 15個
tag_list = soup.find_all(href=url_regexp)
print("tag_list")
print(tag_list)
print("---------------")  # 15個
print("cccc")
print(tag_list[0].string)
# NG print("內容 :", tag_span.string)

tag = soup.find(href=url_regexp)
print(tag["href"], tag.text)

print("---------------")  # 15個

tag_list = soup.find_all(href=url_regexp)
for tag in tag_list:
    print(tag["href"], tag.text)

print("------------------------------")  # 30個

# 使用正規表達式搜尋文字內容
tag_str = soup.find(string="男 -")
print(tag_str)
regexp = re.compile("男 -")
tag_str = soup.find(string=regexp)
print(tag_str)

print("---------------")  # 15個

regexp = re.compile("\w+ -")
tag_list = soup.find_all(string=regexp)
print(tag_list)

print("------------------------------")  # 30個

# 使用正規表達式搜尋電子郵件地址
email_regexp = re.compile("\w+@\w+\.\w+")
tag_str = soup.find(string=email_regexp)
print(tag_str)

print("---------------")  # 15個

tag_list = soup.find_all(string=email_regexp)
print(tag_list)

print("------------------------------")  # 30個

print("找下一個標題<h3>")
cc = soup.find("h3")  # <h3>標題</h3>
for _ in cc:
    print("全部 :", _)
    print("內容 :", _.text)


print("找下一個標題<h3>")
tag = soup.find("h3")
print("h3 :", tag.text)

"""
tag = soup.find("b")  # 找下一個粗體<b>
print("全部 :", tag)
print("內容 :", tag.text)
print("內容 :", tag.string)

tag = soup.find("li", {"id": "q2"})   # 唯一識別碼(id)
tag_q = tag.find("b")  # 找下一個粗體<b>
print("Question :", tag_q.text)

tags_a = tag.find_all("li", {"class": "response"})
for tag in tags_a:
    print("Ans :", tag.text)

tags_a = tag.find_all("li", class_="response")
for tag in tags_a:
    print("Ans :", tag.text)

print("找全部的xx<li> + 條件")
tags_li = soup.find_all("li", class_="response", limit=3)
print("共 :", len(tags_li), "個, 分別是 :")
print(tags_li)
"""
print("------------------------------")  # 30個

tag_ans1 = soup.find("li", class_="response")
print(tag_ans1.text)

tag_ans2 = tag_ans1.find_next()
print(tag_ans2.text)

print("------------------------------")  # 30個

# 用.取
print("用.取 只能找全部的第一個 超連結<a>")
print(soup.a)  # 把第一個 <a></a> 抓出來
print(soup.a.text)
print(soup.a.get("href"))
print(soup.a["href"])

# NG print(soup.a["id"])  # 抓<a></a>的 id 名稱

print("用.取 只能找全部的第一個 標題<h3>")
print(soup.h3)

print("用.取 只能找全部的第一個 段落<p>")
print(soup.p)
print(soup.p.text)
print(soup.p.string)

print("找下一個段落<p> + 條件")
# NG print(soup.p["class"])

print("------------------------------")  # 30個

print("網頁標題 :", soup.title)  # 用來檢查是否有抓到正確的資料
print("網頁標題 整行 :", soup.title)
print("網頁標題 內容 :", soup.title.text)
print("網頁標題 名稱 :", soup.title.name)
print("網頁標題 字串 :", soup.title.string)  # 內容
print("網頁標題 上層 :", soup.title.parent.name)
print("網頁標題 上一層Tag", soup.title.parent)

# 用.取
# print("整個html檔案 :\n", soup.html)  # 整個html檔案
print("整個head標籤 :", soup.html.head)  # 整個head標籤
print("取得網頁標題(內容) :", soup.html.head.title)  # title
print("取得網頁標題(內容) :", soup.html.head.title.string)  # 內容
print("取得網頁標題(全部) :", soup.title)  # 印出整行資料 # <title>網頁標題1</title>
print("取得網頁標題(內容) :", soup.title.string)  # 印出內容資料 # 網頁標題1 內容
print("取得網頁標題(內容) :", soup.meta["charset"])  # 印出內容資料 # 網頁標題1
print("head.meta :", soup.html.head.meta["charset"])

print("------------------------------")  # 30個
# 用find找

# print("網頁html語法區塊：\n", soup.find("html"))  # <html>標籤
print("---------------")  # 15個
print("網頁表頭範圍 :", soup.find("head"))  # <head>標籤
print("---------------")  # 15個
# print("網頁身體範圍：", soup.find("body"))  # <body>標籤
print("---------------")  # 15個

cc = soup.find("title")
print("全部 :", cc)  # 傳回網頁含<title>~</title>
print("內容 :", cc.text)  # 傳回網頁<title>標籤內的資料

print("------------------------------")  # 30個
# 用find找

print("找下一個標題<h3>")
cc = soup.find("h3")
print("共 :", len(cc), "個")
print("全部 :", cc)  # 印出整行資料
print("內容 :", cc.text)  # 只印出text部分

print("---------------")  # 15個

print("找下一個標題<h3> + 條件")
print(soup.find("h3", {"class": "pk"}))
print(soup.find("h3").text)

print("---------------")  # 15個

print("找全部的標題<h3>")
cc = soup.find_all("h3")  # 取得 全部 <h3></h3>
print("共 :", len(cc), "個")

print("\n使用Text屬性列印串列元素 : ")
for c in cc:  # 列印串列元素內容
    print("全部 :", c)
    print("內容 :", c.text)
    print(c.getText())  # 使用getText()方法列印串列元素
    print("---------------")  # 15個

print("找全部的標題<h3> + 條件a")
cc = soup.find_all("h3", {"class": "pk"})
print("共 :", len(cc), "個")
print(cc)

print("找全部的標題<h3> + 條件b")
cc = soup.find_all("h3", limit=2)  # 取得 全部 <h3></h3> + 條件
print("共 :", len(cc), "個, 分別是 :")
for c in cc:  # 列印串列元素內容
    print("全部 :", c)
    print("內容 :", c.text)

print("---------------")  # 15個

# 定位多個標籤，則將標籤打包成一個列表就好了。limit屬性則可以限制數量。
print("多重取得 + 條件")
h1_h3s = soup.find_all(["h1", "h3"], limit=3)  # 多重取得, 找全部的 標題1<h1> 或 標題2<h3>

show_bs4_data(h1_h3s)

print("------------------------------")  # 30個

# 用find找

print("找全部的標籤 + id條件 + 唯一識別碼(id)")
cc = soup.find_all(id="link1")
for c in cc:
    print("全部 :", c)
    print("內容 :", c.text)

print("------------------------------")  # 30個

# 用select_one by class
# class 定位
p = soup.select_one("div.section")
print("取得div.section :", p)  # 印出整行資料
print("取得div.section :", p.text)  # 只印出text部分

print("------------------------------")  # 30個

# 用find找
cc = soup.find(id="author")  # 唯一識別碼(id)
print("全部 :", cc)
print("內容 :", cc.text)

print("------------------------------")  # 30個

print("搜尋HTML標籤的id屬性")

tag_div = soup.find(id="q1")  # 唯一識別碼(id)
print("找下一個超連結<a> q1")
tag_a = tag_div.find("a")
print("全部 :", tag_a)
print("內容 :", tag_a.string)  # 第1個問題 google

tag_div = soup.find(id="q2")  # 唯一識別碼(id)
print("找下一個超連結<a> q2")
tag_a = tag_div.find("a")
print("內容 :", tag_a.string)  # 第2個問題 yahoo

tag_div = soup.find(id="q3")  # 唯一識別碼(id)
print("找下一個超連結<a> q3")
tag_a = tag_div.find("a")
print("內容 :", tag_a.string)  # 第3個問題 wiki

print("---------------")  # 15個

print("class樣式屬性")
tag_li = soup.find(attrs={"class": "response"})
cc = tag_li.find("span")
print("內容 :", cc.string)
"""
# 目前還是只能找到第1個
tag_li = soup.find(attrs={"class": "response"})
cc = tag_li.find("span")
print("內容 :", cc.string)

tag_li = soup.find(attrs={"class": "response"})
cc = tag_li.find("span")
print("內容 :", cc.string)
"""
print("------------------------------")  # 30個
"""找不到第1個
print("搜尋HTML標籤1")
tag_div = soup.find(attrs={"id": "emails"})  # 唯一識別碼(id)
print("內容 :", tag_div.string)  # abc@example.com
"""
print("------------------------------")  # 30個

print("搜尋HTML標籤2")
tag_div = soup.find(attrs={"data-custom": "important"})
print("內容 :", tag_div.string)  # def@example.com

print("------------------------------")  # 30個

print("搜尋HTML標籤3")
tag_div = soup.find(attrs={"id": "email"})  # 唯一識別碼(id)
print("內容 :", tag_div.string)  # ghi@example.com

print("------------------------------")  # 30個

# 使用多條件來搜尋HTML標籤
print("找下一個內容分區元素<div> + 條件")
tag_div = soup.find("div", class_="question")
print("共 :", len(tag_div), "個, 分別是 :")

print(tag_div.prettify())  # pretty打印
print(tag_div)  # <div class="question">電子郵件清單資訊: </div>
print("內容 :", tag_div.string)  # 電子郵件清單資訊:

print("------------------------------")  # 30個

print("找下一個段落<p> + 條件")
tag_p = soup.find("p", class_="question")
print(tag_p.prettify())  # pretty打印

print("段落<p> 全部")
print(
    tag_p
)  # <p class="question"><a href="http://example.com/google">第1個問題 google</a></p>

print("找段落<p> 裡面的<a>")
tag_a = tag_p.find("a")
print("內容 :", tag_a.string)

print("---------------")  # 15個

print("找出所有問卷的題目字串")
print("找全部的段落<p> + 條件")
tag_list = soup.find_all("p", class_="question")  # 找 <p>段落 class為"question"
print("共 :", len(tag_list), "個, 分別是 :")
print("---------------")  # 15個
for tag in tag_list:
    print("全部 :", tag)
    print("內容 :", tag.a.string)
    print("內容 :", tag.a.text)
    print("---------------")  # 15個

print("------------------------------")  # 30個

print("使用limit參數限制搜尋數量")
print("找全部的段落<p> + 條件")
tag_list = soup.find_all(
    "p", class_="question", limit=1
)  # 找 <p>段落 class為"question", 數量1
print("共 :", len(tag_list), "個, 分別是 :")
for tag in tag_list:
    print("全部 :", tag)
    print("內容 :", tag.a.string)
    print("內容 :", tag.a.text)

print("------------------------------------------------------------")  # 60個

print("使用childen屬性取得子標籤")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for child in tag_ul.children:
    print(type(child))

print("------------------------------")  # 30個

print("使用childen屬性取得子標籤")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for child in tag_ul.children:
    if not isinstance(child, NavigableString):
        print(child.name)

print("------------------------------")  # 30個

print("使用屬性向下走訪")
print(soup.html.head.meta["charset"])

print("使用屬性取得所有子標籤")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for child in tag_ul.contents:
    if not isinstance(child, NavigableString):
        print("內容 :", child.span.string)

print("------------------------------")  # 30個

print("使用屬性取得所有子標籤")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for child in tag_ul.children:
    if not isinstance(child, NavigableString):
        print(child.name)
        for tag in child:
            if not isinstance(tag, NavigableString):
                print(tag.name, tag.string)
            else:
                print(tag.replace("\n", ""))

print("------------------------------")  # 30個

print("使用屬性取得所有子孫標籤")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for child in tag_ul.descendants:
    if not isinstance(child, NavigableString):
        print(child.name)

print("------------------------------")  # 30個

print("使用屬性取得所有子孫的文字內容")
tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
for string in tag_ul.strings:
    print(string.replace("\n", ""))

print("------------------------------")  # 30個

tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
# 使用屬性取得父標籤
print(tag_ul.parent.name)
# 使用函數取得父標籤
print(tag_ul.find_parent().name)

print("------------------------------")  # 30個

tag_div = soup.select("#q2")  # 找到第2題
tag_ul = tag_div[0].ul  # 走訪到之下的<ul>
# 使用屬性取得所有祖先標籤
for tag in tag_ul.parents:
    print(tag.name)
# 使用函數取得所有祖先標籤
for tag in tag_ul.find_parents():
    print(tag.name)

print("------------------------------")  # 30個

tag_div = soup.select("#q2")  # 找到第2題
first_li = tag_div[0].ul.li  # 第1個<li>
print(first_li)
# 使用next_sibling屬性取得下一個兄弟標籤
second_li = first_li.next_sibling.next_sibling
print(second_li)
# 呼叫next_sibling()函數取得下一個兄弟標籤
third_li = second_li.find_next_sibling()
print(third_li)

print("------------------------------")  # 30個

print("呼叫next_siblings()函數取得所有兄弟標籤")
for tag in first_li.find_next_siblings():
    print(tag.name, tag.span.string)

print("------------------------------")  # 30個

tag_div = soup.select("#q2")  # 找到第2題
tag_li = tag_div[0].ul.li  # 第1個<li>
third_li = tag_li.find_next_sibling().find_next_sibling()
print(third_li)

""" NG
# 使用previous_sibling屬性取得前一個兄弟標籤
second_li = third_li.previous_sibling.previous_sibling
print(second_li)
# 呼叫previous_sibling()函數取得前一個兄弟標籤
first_li = second_li.find_previous_sibling()
print(first_li)

print("------------------------------")  # 30個

# 呼叫previous_siblings()函數取得所有兄弟標籤
for tag in third_li.find_previous_siblings():
    print(tag.name, tag.span.string)
"""
print("------------------------------")  # 30個

print("用點找html")
tag_html = soup.html  # 找到第<html>標籤
print(type(tag_html), tag_html.name)

print("用點找title")
tag_title = soup.title  # 找到第<title>標籤
print(type(tag_title), tag_title.name)

print("用點找html的.next_element.next_element")
tag_next = tag_html.next_element.next_element
print(type(tag_next), tag_next.name)

print("用點找html的.next_element.next_element")
tag_previous = tag_title.previous_element.previous_element
print(type(tag_previous), tag_previous.name)

print("------------------------------")  # 30個

tag_div = soup.find(id="emails")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")
for element in tag_div.next_elements:
    continue
    if not isinstance(element, NavigableString):
        print(element.name)

print("------------------------------")  # 30個

tag_div = soup.find(id="q1")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")
for element in tag_div.previous_elements:
    continue
    if not isinstance(element, NavigableString):
        print(element.name)

print("------------------------------")  # 30個

print("走訪下一層HTML標籤")
# 使用div屬性取得第1個<div>標籤

# print("內容 :", soup.html.body.div.div.p.a.text)
# print("內容 :", soup.html.body.div.div.p.a.string)

print("------------------------------")  # 30個

print("走訪上一層HTML標籤")
tag_div = soup.select_one("#q1")  # 找到第1題的<div>標籤
tag_li = tag_div.ul.li  # 走訪到之下的<ul>
print("內容 :", tag_li.text)

print("使用parent屬性取得父標籤")
print("內容 :", tag_li.parent.parent.p.a.text)

print("------------------------------")  # 30個

tag_div = soup.select_one("#q2")  # 找到第2題的<div>標籤
print("內容 :", tag_div.find_previous_sibling().p.a.text)
print("內容 :", tag_div.find_next_sibling().p.a.text)

print("------------------------------")  # 30個

print("使用id屬性搜尋<div>標籤")
tag_div = soup.find(id="q2")  # 唯一識別碼(id)
print(tag_div)

print("找下一個超連結<a>")
tag_a = tag_div.find("a")
print("內容 :", tag_a.text)

print("------------------------------")  # 30個

# 使用class屬性搜尋<span>標籤
cc = soup.find(attrs={"class": "score"})
print("內容 :", cc.text)

# 搜尋第2題的第1個<span>標籤
tag_div = soup.find(id="q2")  # 唯一識別碼(id)
cc = tag_div.find(class_="score")
# NG print("內容 :", cc.text)

print("------------------------------")  # 30個

# 使用HTML5的data-屬性搜尋<div>標籤
tag_div = soup.find(attrs={"data-custom": "important"})
print("內容 :", tag_div.text)

print("------------------------------")  # 30個

# 使用文字內容來搜尋標籤
tag_str = soup.find(string="請問你的")
print(tag_str)

tag_str = soup.find(string="10")
print(tag_str)
print(type(tag_str))  # NavigableString型態
# print(tag_str.parent.name)  # 父標籤名稱

tag_str = soup.find(string="男 - ")
print(tag_str)

print("------------------------------")  # 30個

# 測試取出<li>標籤的內容
tag_str = soup.find(string="女 - ")
print(tag_str)
tag_li = soup.find(class_="response")
print("內容 :", tag_li.text)
print("內容 :", tag_li.string)
print("內容 :", tag_li.span.string)

print("------------------------------")  # 30個

print("找下一個內容分區元素<div> + 條件")
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有標籤串列
tag_all = tag_div.find_all(True)
print("共 :", len(tag_all), "個, 分別是 :")
for tag in tag_all:
    print(tag.name)

print("搜尋所有標籤 q2 a")
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有標籤清單
tag_all = tag_div.find_all(True)
print("共 :", len(tag_all), "個, 分別是 :")
for _ in tag_all:
    print(_)

print("------------------------------")  # 30個

print("搜尋所有標籤 q2 b")
# 搜尋所有文字內容
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有文字內容清單
tag_str_list = tag_div.find_all(string=True)
print("共 :", len(tag_str_list), "個, 分別是 :")
for _ in tag_str_list:
    print(_)

print("------------------------------")  # 30個

print("找下一個內容分區元素<div> + 條件")
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有文字內容串列
tag_str_list = tag_div.find_all(string=True)
print("共 :", len(tag_str_list), "個, 分別是 :")
for _ in tag_str_list:
    print(_)

# 找出指定的文字內容串列
tag_str_list = tag_div.find_all(string=["20", "40"])
print("共 :", len(tag_str_list), "個, 分別是 :")
for _ in tag_str_list:
    print(_)

print("------------------------------")  # 30個

print("找下一個內容分區元素<div> + 條件")
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

print("多重取得, 找出所有<p>和<span>標籤")
tag_list = tag_div.find_all(["p", "span"])  # 多重取得, 找全部的 段落<p> 或 xx<span>
for tag in tag_list:
    print("內容 :", tag.name, tag.text.replace("\n", ""))

# 找出指定的文字內容清單
tag_str_list = tag_div.find_all(string=["20", "40"])
print("共 :", len(tag_str_list), "個, 分別是 :")
for _ in tag_str_list:
    print(_)

print("搜尋所有標籤 q2 c")

# 清單指定搜尋條件
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有<p>和<span>標籤
tag_list = tag_div.find_all(["p", "span"])
print("共 :", len(tag_list), "個, 分別是 :")
for _ in tag_list:
    print(_)

print("------------------------------")  # 30個

# 找出class屬性值question或selected的所有標籤
# print("找全部的標籤 + 條件")
tag_list = tag_div.find_all(class_=["question", "selected"])
for tag in tag_list:
    print("內容 :", tag.name, tag.text.replace("\n", ""))

print("------------------------------")  # 30個

# 沒有使用遞迴來找出所有<li>標籤
tag_list = tag_div.find_all("li", recursive=False)
print("tag_list")
print(tag_list)

print("------------------------------")  # 30個

print("找下一個內容分區元素<div> + 條件")
print("搜尋所有標籤 q2 d")
# 沒有使用遞迴來執行搜尋
tag_div = soup.find("div", id="q2")  # 唯一識別碼(id)
print("共 :", len(tag_div), "個, 分別是 :")

# 找出所有<li>子孫標籤
tag_list = tag_div.find_all("li")
for tag in tag_list:
    print("內容 :", tag.text.replace("\n", ""))

# 沒有使用遞迴來找出所有<li>標籤
tag_list = tag_div.find_all("li", recursive=False)
print(tag_list)

print("------------------------------")  # 30個

print("找下一個內容分區元素<div> + 條件")
cc = soup.find("div")
print("共 :", len(cc), "個, 分別是 :")

for tag_div in cc:
    # print(tag_div)
    print(tag_div.text)
    print("---------------")  # 15個

tag_div = cc.select("div:nth-of-type(3)")
# NG print(tag_div[0].prettify())  # pretty打印

print("------------------------------")  # 30個


# 搜尋特定屬性值的標籤
def print_a(tag_a):
    for tag in tag_a:
        print(tag["href"])
    print("---------------")  # 15個


tag_a = soup.select("a[href]")
print_a(tag_a)
tag_a = soup.select("a[href='http://example.com/yahoo']")
print_a(tag_a)
tag_a = soup.select("a[href^='http://example.com']")
print_a(tag_a)
tag_a = soup.select("a[href$='q3']")
print_a(tag_a)
tag_a = soup.select("a[href*='q']")
print_a(tag_a)

print("------------------------------")  # 30個

# 搜尋兄弟標籤
tag_div = soup.find(id="q1")  # 唯一識別碼(id)
print(tag_div.p.a.text)

print("---------------")  # 15個

# 使用select_one()方法搜尋標籤
tag_a = soup.select_one("a[href]")
print(tag_a.prettify())  # pretty打印

print("------------------------------")  # 30個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("片段html ST")
print("------------------------------------------------------------")  # 60個

string_html_data = "<b class='AAAAA'>David Wang</b>"

soup = BeautifulSoup(string_html_data, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.b
print("標籤粗體<b> :", tag)

print("修改標籤屬性為段落<p>")
tag.name = "p"
print("標籤段落<p> :", tag)

print("修改 欄位 class")
tag["class"] = "BBBBB"
print("標籤段落<p> :", tag)

print("新增欄位 id")
tag["id"] = "name"
print("標籤段落<p> :", tag)

print("刪除欄位 class")
del tag["class"]
print("標籤段落<p> :", tag)

print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup("<b class='score'>David Wang</b>", "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.b
print("標籤粗體<b> :", tag)

print("修改標籤內容")
tag.string = "Lion-Mouse"

print("標籤粗體<b> :", tag)

print("------------------------------------------------------------")  # 60個

string_html_data = "<div id='msg' class='body strikeout'>Hello World!</div>"
soup = BeautifulSoup(string_html_data, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.div
print("標籤分區<div> :", tag)
print("標籤分區內容", tag.string)

print("------------------------------")  # 30個

# BeautifulSoup物件
string_html_data = "<div id='msg'>Hello World!</div>"
soup = BeautifulSoup(string_html_data, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.div
print("標籤分區<div> :", tag)

print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup("<b></b>", "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.b
tag.append("David")
print("標籤粗體<b> :", tag)

new_str = NavigableString(" Wang")
tag.append(new_str)
print("標籤粗體<b> :", tag)

print("建立新標籤<a>")
new_tag = soup.new_tag("a", href="http://www.google.com")
tag.append(new_tag)
print("標籤粗體<b> :", tag)

print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup("<p><b>David</b></p>", "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.b
print("標籤粗體<b> :", tag)

print("建立新標籤斜體文字<i>")
new_tag = soup.new_tag("i")
print("新標籤斜體文字<i> :", new_tag)

print("修改標籤內容")
new_tag.string = "Mary"
print("新標籤斜體文字<i> :", new_tag)

tag.insert_before(new_tag)
print("標籤粗體<b> :", tag)

new_string = soup.new_string("John")
print("標籤粗體<b> :", new_string)

tag.insert_after(new_string)
print("標籤粗體<b> :", tag)

tag.clear()

print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup("<p><b>David</b></p>", "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
tag = soup.b
print("標籤粗體<b> :", tag)

print("建立新標籤斜體文字<i>")
new_tag = soup.new_tag("i")
print("新標籤斜體文字<i> :", new_tag)

print("修改標籤內容")
new_tag.string = "Mary"
print("新標籤斜體文字<i> :", new_tag)

print("置換標籤")
tag.replace_with(new_tag)
print("標籤粗體<b> :", tag)

print("------------------------------------------------------------")  # 60個
print("片段html SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("讀取本地html SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 table ST")
print("------------------------------------------------------------")  # 60個

# 讀取本地檔案
html_filename = "data/my_html_01.html"
string_html_data = read_local_html_file(html_filename)

soup = BeautifulSoup(string_html_data, "html.parser")

# <table border="1" class="tt">
# table = soup.find(class_="tt")  # 找到<table> same, 因為這個table的樣式分類class="tt"
tables = soup.find_all("table")  # 找全部的表格<table>
for table in tables:
    # print("全部 :", table)
    rows = table.findAll("tr")  # 找出所有<tr>  # <tr>：table的row
    print("共 :", len(rows), "個, 分別是 :")
    for row in rows:
        rowList = []
        for cell in row.findAll(["td", "th"]):
            rowList.append(cell.get_text().replace("\n", "").replace("\r", ""))
        print(rowList)
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
查詢歷史資料 範例
https://rate.bot.com.tw/xrt/all/2023-03-20
https://rate.bot.com.tw/

(台銀牌告匯率)
https://rate.bot.com.tw/xrt?Lang=zh-TW
"""

url = "https://rate.bot.com.tw/xrt/all/day"
# url = "https://rate.bot.com.tw/xrt?Lang=zh-TW"  # 另一個網址

# 讀取本地檔案
html_filename = "data/currency1126.htm"
string_html_data = read_local_html_file(html_filename)

soup = BeautifulSoup(string_html_data, "lxml")

print(soup.prettify())  # 把排版後的 html 印出來

"""
print("------------------------------------------------------------")  # 60個

# 整理資料存成 csv檔
tag_table = soup.select_one("#ie11andabove > div > table")
rows = tag_table.find_all("tr")
for row in rows:
    # print(row) 資料很多, 都是 html
    for cell in row.find_all(["td", "th"]):
        print(cell.text.replace("\n", "").replace("\r", "").strip())

csvfile = download_foldername + "/tmp_xrt.csv"
with open(csvfile, "w+", newline="", encoding="big5") as fp:
    writer = csv.writer(fp)
    for row in rows:
        lst = []
        for cell in row.find_all(["td", "th"]):
            lst.append(cell.text.replace("\n", "").replace("\r", "").strip())
        writer.writerow(lst)


# for word_entry in wordlist_table.find_all("tr"):
# new_word.append(word_entry.th.text)
# new_word.append(word_entry.td.text)

print("------------------------------")  # 30個


def split_name(name):
    pos = name.find(")")
    return pd.Series({'"幣別"': name[0:pos].strip() + ")"})

csvfile = download_foldername + "/tmp_xrt.csv"
df = pd.read_csv(csvfile, encoding="big5")
df = df.drop(df.index[[0, 1]])
df = df.iloc[:, 0:5]
df.columns = ["幣別", "現金(買)", "現金(賣)", "即期(買)", "即期(賣)"]
df["幣別"] = df["幣別"].apply(split_name)

df.to_csv(download_foldername +"/tmp_xrt2.csv", index=False, encoding="big5")
print("檢視前幾行\n", df.head())

print("------------------------------------------------------------")  # 60個
"""
tables = soup.find_all("table")
# show_bs4_data(tables)
print("table共 :", len(tables), "個, 分別是 :")
for table in tables:
    # print(table)
    print("table內容 :")
    print("class :", table.get("class"))  # 看看是哪個table
    print("summary :", table.get("summary"))
    print("title :", table.get("title"))

print("------------------------------")  # 30個

# 選三層 table tbody tr
rows = soup.select("table tbody tr")  # 找尋 table 裡面的 tbody 裡面的 tr
print("共 :", len(rows), "個, 分別是 :")
print("<tr>個數 :", len(rows))  # <tr>：table的row

cnt = 0
for row in rows:
    # print(row)  # 全部
    # print(row.get_text())  # 去除html
    print(row.get_text(" ", strip=True))  # <tr>裡面 去除html+去除空白, 得到7筆資料
    cnt += 1
    if cnt > 5:
        break

print("------------------------------")  # 30個

#  印出全部資料

print("幣別\t本行買入\t本行賣出\t本行買入\t本行賣出")
for row in rows:
    # print(row)  # 全部
    tds = row.find_all("td")  # 找 row 裡面的 <td>
    # print(tds)
    if len(tds) > 4:
        currency = tds[0].get_text(strip=True)  # <td>裡面 去除html+去除空白
        cash_buy = tds[1].get_text(strip=True)  # <td>裡面 去除html+去除空白
        cash_sell = tds[2].get_text(strip=True)  # <td>裡面 去除html+去除空白
        spot_buy = tds[3].get_text(strip=True)  # <td>裡面 去除html+去除空白
        spot_sell = tds[4].get_text(strip=True)  # <td>裡面 去除html+去除空白
        print(
            currency, "\t", cash_buy, "\t", cash_sell, "\t", spot_buy, "\t", spot_sell
        )
        print("------------------------------")  # 30個

print("------------------------------")  # 30個

print("多重條件選擇, 直接選擇 table + tr + td")
# 選三層 table tr td
cells = soup.select("table tr td")  # 尋找talbe標籤裡面的tr標籤裡面的td標籤 三者都要符合的抓出來
print("符合條件的資料", len(cells), "筆")

# 剛好有 19種匯率 各有 6筆資料 6*19=114

# print(cells)
for cell in cells:
    # many print(cell.text.strip())
    pass

print("------------------------------")  # 30個

print("取得 幣別, 多重條件選擇, 直接選擇 table + tr + td條件")
# 選多層
dnames = soup.select("table tr td[data-table=幣別] div.visible-phone")
print("符合條件的資料", len(dnames), "筆")

# print(dnames)
names = list()
for dname in dnames:
    names.append(dname.text.strip())
    print(dname.text.strip())

print("------------------------------")  # 30個

print("取得 本行即期買入, 多重條件選擇, 直接選擇 table + tr + td條件")
# 選多層
buyingrates = soup.select("table tr td[data-table=本行即期買入]")
print("符合條件的資料", len(buyingrates), "筆")

# many print(buyingrates)
for price in buyingrates:
    print(price.text.strip())

print("---------------")  # 15個

prices = list()
for price in buyingrates:
    prices.append(price.text.strip())
print(prices)

print("------------------------------")  # 30個

print("用 zip 組合起來")
rates = zip(names, prices)
for rate in rates:
    print(rate)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁 分析 9")

# 教育部全球資訊網-即時新聞, 第一頁
url = "https://www.edu.tw/News.aspx?n=9E7AC85F1954DDA8&sms=169B8E91BB75571F"
soup = get_soup_from_url(url)

print(soup.prettify())  # 把排版後的 html 印出來

print("------------------------------")  # 30個

tables = soup.find_all("table")  # 找全部的表格<table>
for table in tables:
    # print("全部 :", table)
    rows = table.findAll("tr")  # 找出所有<tr>  # <tr>：table的row
    print("共 :", len(rows), "個, 分別是 :")
    for row in rows:
        rowList = []
        for cell in row.findAll(["td", "th"]):
            rowList.append(cell.get_text().replace("\n", "").replace("\r", ""))
        print(rowList)
    print("---------------")  # 15個

print("------------------------------")  # 30個

table = soup.find("table")  # 先找出table

cc = table.find_all("tr")  # 取得 全部 <tr></tr>  # <tr>：table的row
"""
row : <tr class="question_tr">
<td align="center" style="width:20%;">115-11-26</td><td>
<a class="css_mark" href="News_Content.aspx?n=9E7AC85F1954DDA8&amp;sms=169B8E91BB75571F&amp;s=A7E3710117DF1232" id="ContentPlaceHolder1_gvIndex_lnkTitle_15">臺美教育合作再拓展─教育部與美國愛達荷州、奧克拉荷馬州續簽教育合作備忘錄，並落實北卡羅萊納州教育交流</a>
</td><td align="left" style="width:20%;">國際及兩岸教育司</td>
</tr>

臺美教育合作再拓展─教育部與美國愛達荷州、奧克拉荷馬州續簽教育合作備忘錄，並落實北卡羅萊納州教育交流
"""

for row in cc:
    print("<tr> :", row)
    print("<td> :", row.find_all("td"))
    cells = row.find_all("td")  # 取得 全部 <td></td>  # <td>：定義表格的資料行
    # 每一個資料行內 有兩個<td>, 只要找有<a>的
    for cell in cells:
        a = cell.find("a")
        if a is not None and a.text != "下一頁":
            print(a.text)
            print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("汽、柴、燃油歷史價格")

url = "https://vipmbr.cpc.com.tw/mbwebs/showhistoryprice_oil.aspx"

soup = get_soup_from_url(url)

print(soup.prettify())  # 把排版後的 html 印出來

print("------------------------------")  # 30個

tables = soup.find_all("table")  # 找全部的表格<table>
for table in tables:
    # print("全部 :", table)
    rows = table.findAll("tr")  # 找出所有<tr>  # <tr>：table的row
    print("共 :", len(rows), "個, 分別是 :")
    cnt = 0
    for row in rows:
        rowList = []
        for cell in row.findAll(["td", "th"]):
            rowList.append(cell.get_text().replace("\n", "").replace("\r", ""))
        # print(rowList)
        # print(type(rowList))
        if rowList[1] != "":
            print(
                "日期 :",
                rowList[0],
                "無鉛汽油92",
                rowList[1],
                "無鉛汽油95",
                rowList[2],
                "無鉛汽油98",
                rowList[3],
            )
        cnt += 1
        if cnt > 20:
            break

print("------------------------------------------------------------")  # 60個
print("統一發票")
print("------------------------------------------------------------")  # 60個

## 取得發票號碼

print("BeautifulSoup 測試 57")

url = "https://invoice.etax.nat.gov.tw/index.html"

html_data = requests.get(url)  # 取得網頁內容
html_data.encoding = "utf-8"  # 因為該網頁編碼為 utf-8，加上 .encoding 避免亂碼

soup = BeautifulSoup(html_data.text, "html.parser")  # 轉換成標籤樹
print(soup.prettify())  # 把排版後的 html 印出來

# 取出中獎號碼的位置  # 有點 尋找class="container-fluid"
td = soup.select(".container-fluid")[0].select(".etw-tbiggest")  # 有點 尋找class="xxxxxxx"
ns = td[0].getText()  # 特別獎
n1 = td[1].getText()  # 特獎
# 頭獎，因為存入串列會出現 /n 換行符，使用 [-8:] 取出最後八碼
n2 = [td[2].getText()[-8:], td[3].getText()[-8:], td[4].getText()[-8:]]
print("特別獎 :", ns)
print("特獎 :", n1)
print("頭獎 :", n2)

print("------------------------------")  # 30個

# 直接把 table 的資料抓出來
tables = soup.find_all("table")  # 找全部的表格<table>
for table in tables:
    print("全部 :", table)
    rows = table.findAll("tr")  # 找出所有<tr>  # <tr>：table的row
    print("共 :", len(rows), "個, 分別是 :")
    for row in rows:
        rowList = []
        for cell in row.findAll(["td", "th"]):
            rowList.append(cell.get_text().replace("\n", "").replace("\r", ""))
        print(rowList)
    print("---------------")  # 15個
    for row in rows:
        # print(row)
        tag_p = row.select(".text-center")  # 有點 尋找class="text-center"
        for _ in tag_p:
            print(_.text.strip(), end="\t")

        tag_p = row.select(".etw-tbiggest")  # 有點 尋找class="etw-tbiggest"
        for _ in tag_p:
            print(_.text.strip(), end="\t")

        tag_p = row.select(".mb-0")  # 有點 尋找class="mb-0"
        for _ in tag_p:
            print(_.text.strip(), end="\t")
        print()
        print("---------------")  # 15個
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 081~109年大溪區歷年人口數、戶數統計
url = "https://www.daxi-hro.tycg.gov.tw/News_Content.aspx?n=13267&s=1092867"

content = requests.get(url).text
soup = BeautifulSoup(content, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

tables = soup.find_all("table")  # 找全部的表格<table>
print("共 :", len(tables), "個, 分別是 :")

idx = 1
for table in tables:
    print("第", idx, "個表格")
    # print("全部 :", table)
    # print("Text :", table.text)
    rows = table.findAll("tr")  # 找出所有<tr>  # <tr>：table的row
    print("共 :", len(rows), "個, 分別是 :")
    for row in rows:
        rowList = []
        for cell in row.findAll(["td", "th"]):
            # cc = cell.get_text().replace("\n", "").replace("\r", "")
            cc = cell.get_text()
            # \s 會匹配所有 Unicode 空白字元，將它們替換為後者
            cc = re.sub("\s+", "", cc)  # 刪除多餘的空格
            rowList.append(cc)
        print(rowList)
    print("---------------")  # 15個
    idx += 1

print("------------------------------")  # 30個

print("人口統計")

person_data = list()  # 人口統計資料
data1 = soup.find("tbody")
print("tbody")
# print(data1)

rows = data1.find_all("tr")
print("共 :", len(rows), "個, 分別是 :")
for row in rows:
    # print("row :", row)
    cols = row.find_all("td")
    for _ in cols:
        continue
        print(_.text)

    if len(cols) > 0:
        if cols[1].text != "─":
            person_data.append(
                (
                    (int)(cols[0].text.strip()[:-1]),
                    (int)(cols[1].text),
                    (int)(cols[2].text),
                    (int)(cols[3].text),
                )
            )
            """
            print(
                "aaaa",
                (int)(cols[0].text.strip()[:-1]),
                (int)(cols[1].text),
                (int)(cols[2].text),
                (int)(cols[3].text),
            )
            """
        else:
            print("xxxxxx1111")
    else:
        print("xxxxxx2222")

person_data.reverse()  # 反相
length = len(person_data)
print("共 :", length, "個, 分別是 :")
year1 = []
person1 = []
person2 = []
person3 = []
for i in range(0, length):
    year1.append(person_data[i][0])
    person1.append(person_data[i][1])
    person2.append(person_data[i][2])
    person3.append(person_data[i][3])

print("年")
print(year1)
print("男")
print(person1)
print("女")
print(person2)
print("合計")
print(person3)

print("------------------------------")  # 30個

print("戶數統計")

house_data = list()  # 戶數統計資料
data1 = soup.select("table[summary^='歷年戶數統計列表排版用']")[0]
# print(data1)

rows = data1.find_all("tr")
for row in rows:
    cols = row.find_all("td")
    if len(cols) > 0:
        if cols[1].text != "─":
            house_data.append(((int)(cols[0].text.strip()[:-1]), (int)(cols[1].text)))
        else:
            print("xxxxxx1111")
    else:
        print("xxxxxx2222")

house_data.reverse()  # 反相
length = len(house_data)
print("共 :", length, "個, 分別是 :")
year2 = []
house = []
for i in range(0, length):
    year2.append(house_data[i][0])
    house.append(house_data[i][1])

print("年")
print(year2)
print("戶數")
print(house)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 01 抓取一個網頁的所有圖片檔")

# 文淵閣工作室官網
url = "http://www.e-happy.com.tw"

domain = "{}://{}".format(
    urllib.parse.urlparse(url).scheme, urllib.parse.urlparse(url).hostname
)
print("domain :", domain)

html_data = get_html_data1(url)
soup = BeautifulSoup(html_data.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

print("多重取得")
imglist = soup.find_all(["a", "img"])  # 多重取得, 找全部的 超連結<a> 或 影像<img>

print("共 :", len(imglist), "個, 分別是 :")

for img in imglist:
    # print("全部 :", img)
    if img.get("src") == None:
        continue

    img_url = img["src"]  # = img.get("src")
    print("網址 :", img_url)
    href = img.get("href")
    targets = [img_url, href]
    for t in targets:
        if t != None and (".jpg" in t or ".png" in t):
            if t.startswith("http"):
                full_path = t
                print("A遠端檔案 :", full_path)
            else:
                full_path = domain + t
                print("B遠端檔案 :", full_path)
            filename = full_path.split("/")[-1]
            # same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名
            ext = filename.split(".")[-1]
            filename = filename.split(".")[-2]
            if "jpg" in ext:
                filename = filename + ".jpg"
            else:
                filename = filename + ".png"

            print("遠端檔案 :", filename)
            image = urlopen(full_path)
            img_filename = os.path.join(download_foldername, filename)
            print("本地檔案 :", img_filename)
            fp = open(img_filename, "wb")
            fp.write(image.read())
            fp.close()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 06")

url = "https://newcar.u-car.com.tw/newcar"
soup = get_soup_from_url(url)

print(soup.prettify())  # 把排版後的 html 印出來

print("抓出 下拉式選單 的項目")

# 用select選
# <select id="makeselect" name="makeselect">
makes = soup.select("#makeselect > option")
makers = dict()
for make in makes:
    if make["value"] != "0":
        makers[int(make["value"])] = make.text

print("選擇品牌, 個數 :", len(makers))
print(makers)
cnt = 0
for maker in makers:
    print(maker, makers[maker])
    cnt += 1
    if cnt > 10:
        break

print("------------------------------")  # 30個

# 用select選
models = soup.select("#modelselect > option")
cars = list()
for model in models:
    if model["value"] != "0":
        car = dict()
        car["id"] = int(model["value"])
        car["make"] = int(model["data-make"])
        car["make-name"] = makers[car["make"]]
        car["name"] = model.text
        cars.append(car)

print("選擇車款, 個數 :", len(cars))
print(cars)
cnt = 0
for car in cars:
    print(car)
    cnt += 1
    if cnt > 10:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://udn.com/news/cate/2/7225"  # 全球頭條新聞
newshtml = requests.get(url)
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML
items = soup.find("div", "area")
items = items.find_all("div", "ms-info")
for item in items:
    txt = item.h1.text
    print(txt)
    print()

print("------------------------------------------------------------")  # 60個

url = "https://money.udn.com/money/cate/5591"  # 經濟日報新聞
newshtml = requests.get(url)
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML
itemobj = soup.find("div", "category_box_list author")
items = itemobj.find_all("dt", "more_5612")
for item in items:
    txt = item.a.text.strip()
    print(txt)

print("------------------------------------------------------------")  # 60個

# ch10_5.py

url = "https://www.chinatimes.com/world/?chdtv"
newshtml = requests.get(url)  # 中國時報新聞
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML
itemobj = soup.find("section", "hot-news")
itemobj = itemobj.find("ol", "vertical-list")
items = itemobj.find_all("li")
for item in items:
    txt = item.h4.text
    print(txt)

print("------------------------------------------------------------")  # 60個

# ch10_6.py

url = "https://www.chinatimes.com/newspapers/2602?chdtv"
newshtml = requests.get(url)  # 工商時報熱門新聞
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML
itemobj = soup.find("section", "hot-news")
print(itemobj.h4.text, "\n")  # 熱門新聞標題
itemobj = itemobj.find("ol", "vertical-list")
items = itemobj.find_all("li")
for item in items:
    txt = item.h4.text
    print(txt)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 09a udn news")
print("聯合新聞網 快訊")

url = "https://udn.com/news/breaknews/1"  # 聯合新聞網, 快訊
soup = get_soup_from_url(url)

# 用find找
print("找全部的標題<h2> + 條件")
# 找 <h2 class="breaking-news">
cc = soup.find_all("h2", {"class": "breaking-news"})

# show_bs4_data(cc)

print("共 :", len(cc), "個, 分別是 :")
for _ in cc:
    # print("全部 :", _)
    # print("內容 :", _.text)
    # print(_.getText()) same
    print(_.a["title"])  # 找此條件下的<a>的title項資料
    print("---------------")  # 15個

""" example
<h2 class="breaking-news">
	<a href="https://global.udn.com/global_vision/story/8663/9896684?from=redpush" title="國家做兒童儲蓄帳戶可行嗎？看英國怎麼落實政策" data-story_list="list_快訊" data-content_level="開放閱讀">
		<span class="breaking-news__title">國家做兒童儲蓄帳戶可行嗎？看英國怎麼落實政策</span>
		<time class="breaking-news__time" datetime="12:52">12:52</time>
	</a>
</h2>
"""

print("------------------------------")  # 30個

# 用find找
# print("找全部的標籤 + 條件")
# 找 <div class="story-list__text">
cc = soup.find_all(class_="story-list__text")
print("共 :", len(cc), "個, 分別是 :")

""" example
<div class="story-list__text">
<h2>
    <a data-content_level="開放閱讀" data-story_list="list_即時" href="/news/story/7324/9912937?from=udn-ch1_breaknews-1-0-news" title="大矽谷等重大建設計畫 鍾東錦要求團隊排除困難加緊推動">大矽谷等重大建設計畫 鍾東錦要求團隊排除困難加緊推動</a>
</h2>
<p>
    <a data-content_level="開放閱讀" data-story_list="list_即時" href="/news/story/7324/9912937?from=udn-ch1_breaknews-1-0-news">苗栗縣長鍾東錦勝選後，今天第一次縣務會議，「點名」大矽谷推動計畫等重大建設，要求團隊上緊發條，尤其是賴清德總統重要政見大矽谷，要捉緊方向排除困難，定調苗栗有利條件「推銷」促成，感謝縣民支持與信任，並以政績回應鄉親期待。</a>
</p>
<div class="story-list__info">
<span class="story-list__view"><i class="i-eye-3"></i>23</span>
<time class="story-list__time">2026-12-01 13:13</time>
</div>
</div>
"""

for _ in cc:
    # print(_)
    title = _.find("h2")  # 找出裡面的第一個標籤標題<h2>
    try:
        """<a data-content_level="開放閱讀"
        data-story_list="list_即時"
        href="/news/story/7324/9912937?from=udn-ch1_breaknews-1-0-news"
        title="大矽谷等重大建設計畫 鍾東錦要求團隊排除困難加緊推動">大矽谷等重大建設計畫 鍾東錦要求團隊排除困難加緊推動
        </a>"""
        # print("全部<h2></h2> :", title)
        print("標題 :", title.a["title"])
        # print("連結 :", title.a["href"])
        item = dict()  # 字典
        item["title"] = title.a["title"]
        if not title.a["href"].startswith("http"):
            item["link"] = "https://udn.com{}".format(title.a["href"])
        else:
            item["link"] = title.a["href"]
        print("連結 :", item["link"])
    except:
        pass

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# pppppppppppp
print("BeautifulSoup 測試 09a udn news")
print("聯合新聞網 快訊")

url = "https://udn.com/news/breaknews/1"  # 聯合新聞網, 快訊

domain = "{}://{}".format(
    urllib.parse.urlparse(url).scheme, urllib.parse.urlparse(url).hostname
)
print("domain :", domain)

soup = get_soup_from_url(url)
# print(soup.prettify())  # 把排版後的 html 印出來

# 用find找
print("多重取得")
all_links = soup.find_all(["a", "img"])  # 多重取得, 找全部的 超連結<a> 或 影像<img>
print("共 :", len(all_links), "個, 分別是 :")
show_bs4_data(all_links)

flag_break = False
cnt = 0
for link in all_links:
    if flag_break == True:
        break
    src = link.get("src")
    href = link.get("href")
    targets = [src, href]
    # print("targets :",targets)
    for t in targets:
        if t != None and (".jpg" in t or ".png" in t):
            if t.startswith("https"):
                # print("遠端檔案https開頭")
                full_path = t
            else:
                # print("非https開頭")
                full_path = domain + t
            # print("全部 :", full_path)

            filename = full_path.split("/")[-1]
            # same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名
            # print("前面 :", full_path)

            ext = filename.split(".")[-1]
            # print("後面 :", full_path)

            filename = filename.split(".")[-2]
            if "jpg" in ext:
                filename = filename + ".jpg"
            else:
                filename = filename + ".png"

            # print("結果 :", filename)
            image = urlopen(full_path)
            img_filename = os.path.join(download_foldername, filename)
            print("本地檔案 :", img_filename)
            fp = open(img_filename, "wb")
            fp.write(image.read())
            fp.close()
            print("------------------------------")  # 30個

            cnt += 1
            if cnt > 10:
                print("滿10離開")
                print("滿10離開")
                print("滿10離開")
                flag_break = True
                break
        else:
            # print("XXXXXXXX")
            pass

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 12")

# 抓取網站上的驗證碼圖片

# 監理站服務網
url = "https://www.mvdis.gov.tw/m3-emv-plate/webpickno/queryPickNo#"
# html_data = requests.get(url)
# soup = BeautifulSoup(html_data.text, "html.parser")
soup = get_soup_from_url(url)

print(soup.prettify())  # 把排版後的 html 印出來

"""
<th align="right">
    <label for="txtVerify">
        驗證碼：
    </label>
</th>

<td align="left">
    <input class="ipt_std form_mini" id="validateStr" name="validateStr" size="8" type="text" uppercase="true"/>
    <img align="absbottom" alt="驗證碼" border="0" id="pickimg" src="/m3-emv-plate/captchaImg.jpg"/>
    <a href="#" onclick="$('#pickimg').attr('src','/m3-emv-plate/captchaImg.jpg?'+new Date());return false;">
        換一張
    </a>
</td>
"""

# 用find找 <img>圖片, 找唯一識別碼id="pickimg"
captcha_image = soup.find("img", id="pickimg")["src"]
print("captcha_image :", captcha_image)

# print("找全部的超連結<a> + 條件")????
csrf_token = soup.find_all("input", type="hidden")

image_url = urllib.parse.urljoin("https://www.mvdis.gov.tw/", captcha_image)
print("image_url :", image_url)

# 驗證碼 = 0123456789
captcha = "0123456789"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.135 Safari/537.36",
    "Cookie": "DWRSESSIONID=qNiI6i9UPxr4DV2G7PrFV8pkahn; _ga=GA1.3.1352658715.1598224971; BSESSIONID1=D106D274717EDF2C4EFDD9D698E61581.tsb22; _gid=GA1.3.615895194.1598974412; JSESSIONID1=B71AEB3133E436EA9619A6F6F3CDA2EA.tsp12",
}
data = {
    "method": "qryPickNo",
    "selDeptCode": "2",
    "selStationCode": "30",
    "selWindowNo": "01",
    "selCarType": "M",
    "selEnergyType": "C",
    "selPlateType": "F",
    "plateVer": "2",
    "validateStr": str(captcha),
    "queryType": 0,
    "queryNo": "*",
    "CSRFToken": str(csrf_token[2]["value"]),
}

html = requests.post(
    "https://www.mvdis.gov.tw/m3-emv-plate/webpickno/queryPickNo",
    data=data,
    headers=headers,
).text
soup = BeautifulSoup(html, "html.parser")

print(soup.prettify())  # 把排版後的 html 印出來

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 14")

# Python 測試 BeautifulSoup Yahoo電影 台北票房榜

from urllib import request
from urllib import parse

# urlopen https時需要驗證一次SSL證書，
# 當網站目標使用自簽名的證書時就會跳出錯誤
# 使用SSL module把證書驗證改成不需要驗證
context = ssl._create_unverified_context()

url = "https://movies.yahoo.com.tw/chart.html"
req_obj = request.Request(url)

""" NG
# with request.urlopen(req_obj, context=context) as res_obj:
with request.urlopen(req_obj) as res_obj:
    html_data = res_obj.read()
    html_data = html_data.decode("utf-8")
    print(html_data)
    soup = BeautifulSoup(html_data, "html.parser")
    print("找全部的內容分區元素<div> + 條件")
    rows = soup.find_all("div", class_="tr")

    colname = list(rows.pop(0).stripped_strings)
    contents = []
    for row in rows:
        thisweek_rank = row.find_next("div", attrs={"class": "td"})
        updown = thisweek_rank.find_next("div")
        lastweek_rank = updown.find_next("div")

        if thisweek_rank.string == str(1):
            movie_title = lastweek_rank.find_next("h2")
        else:
            movie_title = lastweek_rank.find_next("div", attrs={"class": "rank_txt"})

        release_date = movie_title.find_next("div", attrs={"class": "td"})
        trailer = release_date.find_next("div", attrs={"class": "td"})

        if trailer.find("a") is None:
            trailer_address = ""
        else:
            trailer_address = trailer.find("a")["href"]  # 輸出第一個 a tag 的 href 屬性內容

        starts = row.find("h6", attrs={"class": "count"})
        lastweek_rank = lastweek_rank.string if lastweek_rank.string else ""

        c = [
            thisweek_rank.string,
            lastweek_rank,
            movie_title.string,
            release_date.string,
            trailer_address,
            starts.string,
        ]
        print("加入: ", c)
        contents.append(c)

print(contents)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 16 好樂迪")

# 好樂迪 K歌排行

from urllib import request
from urllib import parse

# urlopen https時需要驗證一次SSL證書，
# 當網站目標使用自簽名的證書時就會跳出錯誤
# 使用SSL module把證書驗證改成不需要驗證
# context = ssl._create_unverified_context()
# 使用 ssl 模組，避免遇到 CERTIFICATE_VERIFY_FAILED 錯誤
context = ssl._create_unverified_context()

# 給好樂迪的網址建立 Request, 台語點播排行
url = "https://www.holiday.com.tw/SongInfo/SongList.aspx?st=top&lt=tt"
req_obj = request.Request(url)

# NG 抓不到資料

song_list = []
# 發送 request
with request.urlopen(req_obj, context=context) as res_obj:
    # 將 response 讀回並用 utf8 decode
    resp = res_obj.read().decode("utf-8")
    # 使用 html.parser
    soup = BeautifulSoup(resp, "html.parser")
    print(soup.prettify())  # 把排版後的 html 印出來

    # NG 抓不到資料
    # 用 find 找到 id 為 ctl00_ContentPlaceHolder1_dgSong 的 table 標籤，並回傳 table 內全部的 tr 內容
    rank_table = soup.find("table", id="ctl00_ContentPlaceHolder1_dgSong").find_all(
        "tr"
    )

    # 由於要避開 table 的第一列 tr 資料以及最後一列 tr 資料，所以取 [1:-2]
    for rt in rank_table[1:-2]:
        # 找到全部的 td 並取得第 5 個 td(index 是 4)
        song_name = rt.find_all("td")[4]
        # 找到第一個 a 這個標籤，因為只有歌手的資料被 a tag 包住
        singer = rt.find("a")
        # 把歌曲跟歌手的資料轉成 string 並去前後空白塞到一個 song_list
    song_list.append([song_name.string.strip(), singer.string.strip()])

# 把 song_list 使用 pandas 模組轉成 dataframe 用於後面資料分析
df = pd.DataFrame(song_list, columns=["song", "singer"])
print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 博碩文化

home = "https://www.drmaster.com.tw/"

url = "http://www.drmaster.com.tw/Publish_Newbook.asp"  # 博碩文化新書網頁
html_data = requests.get(url)
html_data.encoding = "utf-8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")
# soup = get_soup_from_url(url) same

print(soup.prettify())  # 把排版後的 html 印出來

"""
# 有很多表格,  不好用
tables = soup.find_all("table")
print("table共 :", len(tables), "個, 分別是 :")
idx=1
for table in tables:
    print("第",idx,"個表格")
    print(type(table))
    print(len(table))
    # print(table)
    idx+=1
    print("------------------------------")  # 30個
print("------------------------------")  # 30個
"""
# 發現新書資料都放在 <td class="style2"> 之下
# 尋找所有 <td class="style2"> xxxx </td>

print("用select選全部 class='style2'")
cc = soup.select(".style2")  # 有點 尋找class="style2"

print("顯示新書書名")
print("共 :", len(cc), "個, 分別是 :")
for _ in cc:
    # print("全部 :", _)
    print("書名 :", _.text)
    # print(_.getText()) same

print("------------------------------")  # 30個

# 發現新書資料的圖片都放在<td><a><img>之下

# <td><a href="bookinfo.asp?BookID=MP22615">
# <img border="0" height="230" src="/Cover/MP22615.png" width="170"/></a></td>

# <td ><a href="bookinfo.asp?BookID=MM32602">
# <img src="/Cover/MM32602.png" width="170" height="230" border="0" ></a></td>

# 選兩層 td a
imglist = soup.select("td a")
print("td a共 :", len(imglist), "個, 分別是 :")
for img in imglist:
    href = img.get("href")  # 讀取 href 屬性內容
    # print("全部 :", img)
    # print("內容 :", img.text)
    # print(img.getText()) same
    book_url = home + href
    if "BookID" in book_url:
        print("book_url :", book_url)

print("找新書資料的圖片")
print("用select選全部 <td> 的 <a> 的 <img>")
# 選三層 td a img
imglist = soup.select("td a img")

imglistOk = []

# 逐一取得博碩新書圖檔並放入images資料夾下

print("顯示新書圖片連結")
print("共 :", len(imglist), "個, 分別是 :")
for img in imglist:
    # print("全部 :", img)
    # print("內容 :", img.text)
    # print(img.getText()) same
    img_url = img["src"]  # = img.get("src")

    if "http" in img_url:
        # print("遠端檔案 :", img_url)
        pass
    else:
        img_url = home + img_url
        # print("本地檔案 :", img_url)

    # print("url :", img_url)
    if "http" in img_url:
        if "Cover" in img_url:
            imglistOk.append(img_url)

html_filename = "tmp_newbook333444.html"
if os.path.exists(html_filename):
    os.remove(html_filename)
fp = open(html_filename, "w", encoding="utf-8")

fp.write("<html>\n")
fp.write("<meta charset='utf-8'>\n")
fp.write("<body>\n")
fp.write("<table border>\n")
fp.write("<tr><td>書號</td><td>圖</td><td>書名</td></tr>\n")

print("---------------")  # 15個

listBookName = soup.select(".style2")  # 有點 尋找class="style2"
print("listBookName 共 :", len(listBookName), "個")
print(listBookName)
print("---------------")  # 15個
print("imglistOk 共 :", len(imglistOk), "個")
print(imglistOk)
print("---------------")  # 15個

for n in range(len(listBookName)):
    print("第", n, "筆 :", imglistOk[n])
    fp.write("<tr>\n")
    fp.write("<td>%s</td>\n" % (imglistOk[n].split(".")[0]))
    # fp.write('<td><img src="images/%s" width="100"></td>\n' % (imglistOk[n]))
    fp.write('<td><img src="%s" width="100"></td>\n' % (imglistOk[n]))
    fp.write("<td>%s</td>\n" % (listBookName[n].text))
    fp.write("</tr>\n")
fp.write("</table>\n")
fp.write("</body>\n")
fp.write("</html>\n")
fp.close()

print("網頁建置成功 :", html_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 24 中央通訊社新聞")

url = "https://www.cna.com.tw/news/aopl/201901050192.aspx"  # 加州保齡球館爆槍擊案 警方：3死4傷
url = "https://www.cna.com.tw/news/ait/202308280292.aspx"  # 繼探月成功後 印度又將發射太陽探測器

from fake_useragent import UserAgent

ua = UserAgent()
headers = {"user-agent": ua.random}

# html_data = requests.get(url) NG, 要用 headers
html_data = requests.get(url, headers=headers)  # 取得網頁內容

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")  # 解析原始碼
print(soup.prettify())  # 把排版後的 html 印出來

print("找下一個內容分區元素<div> + 條件")
article = soup.find("div", class_="paragraph")
print("共 :", len(article), "個, 分別是 :")
cnt = 0
for aa in article:
    print("aa :", aa)
    print("---------------")  # 15個
    cnt += 1
    if cnt > 4:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("iT邦幫忙 技術文章 熱門")

url = "https://ithelp.ithome.com.tw/articles?tab=hot"

response = requests.get(
    url,
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    },
)

# print(response.text)

soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# 找 h3 下 class="qa-list__title" 裡面的<a>
# <h3 class="qa-list__title">
# <a class="qa-list__title-link" href="https://ithelp.ithome.com.tw/articles/10425484">
# 當我們還在爭論 AI 會不會寫程式，有些開發者的產出已成長 10 倍</a></h3>
cc = soup.select("h3.qa-list__title a")
print("共 :", len(cc), "個, 分別是 :")
for d in cc:
    print("標題 :", d.text)
    print("連結 :", d["href"])  # 取<a>標籤中的href : d["href"]
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# use 「request」 to ask request for certain url，傳送需求，需要對方同意才可以繼續使用該url
# User-Agent(使用者代理)，讓網站認為你是真人

print("iT邦幫忙 鐵人賽, 抓不到資料")

url = "https://ithelp.ithome.com.tw/m/users/20138060/ironman/3885"

response = requests.get(
    url,
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    },
)

# 資料爬取 要取得網站上的甚麼資料，利用html.parseer(HTML解析器)來解析網站，再來因為我們要取得的是文章標題，所以形式是text。程式碼如下:
soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

print(soup.title)
# print(soup.head)
print(soup.head.title)
print(soup.head.title.string)
print(soup.select("body.h3"))
print(soup.find_all("href"))

cc = soup.select("h3")
print("共 :", len(cc), "個, 分別是 :")
for d in cc:
    print(d["href"], d.text)
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 26")

url = "https://www.mobile01.com/topiclist.php?f=751"

from fake_useragent import UserAgent

ua = UserAgent()
headers = {"user-agent": ua.random}

# 不使用headers, 無法抓資料
# html_data = requests.get(url)

# 使用headers
# 還是 NG
html_data = requests.get(url, headers=headers)  # 取得網頁內容
print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")  # 解析原始碼
print(soup.prettify())  # 把排版後的 html 印出來

print("找全部的超連結<a> + 條件")
pages = soup.find_all("a", class_="c-pagination")

""" NG
print("本討論區的最後一頁是：", end="\t")
print(pages[-1].text)

print("找全部的內容分區元素<div> + 條件")
titles = soup.find_all("div", class_="c-listTableTd__title")

print("共 :", len(titles), "個, 分別是 :")

cnt = 0
for title in titles:
    print("------------------------------")  # 30個
    print("全部 :", title)
    print("內容 :", title.a.text)
    print("連結 :", title.a["href"])
    print("---------------")  # 15個
    cnt += 1
    if cnt > 5:
        break

print("------------------------------")  # 30個

print("找全部的超連結<a> +  條件")
pages = soup.find_all("a", class_="c-pagination")
last_page = int(pages[-1].text)
print("共有 :", last_page, " 頁")
url_pattern = "https://www.mobile01.com/topiclist.php?f=751&p={}"

last_page = 1

for page in range(1, last_page + 1):
    current_url = url_pattern.format(page)
    html_data = requests.get(current_url, headers=headers)
    soup = BeautifulSoup(html_data.text, "html.parser")
    # print(soup.prettify())  # 把排版後的 html 印出來
    print("找全部的內容分區元素<div> + 條件")
    titles = soup.find_all("div", class_="c-listTableTd__title")
    cnt = 0
    for title in titles:
        print("------------------------------")  # 30個
        print("內容 :", title.a.text)
        print("連結 :", title.a["href"])
        print("---------------")  # 15個
        cnt += 1
        if cnt > 5:
            break
    time.sleep(3)
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 31 飛比價格 搜尋 raspberry pi 3 / CDA-A6")

url = "https://feebee.com.tw/s/?q=raspberry+pi+3"
url = "https://feebee.com.tw/s/?q=CDA-A6"

html_data = requests.get(url)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text.encode("utf-8"), "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# 尋找 <li class="pure-g items campaign js-item-container" data-conversion= .....
cc = soup.select(".campaign")  # 有點 尋找class="campaign"
print("共 :", len(cc), "個")

cnt = 0
for _ in cc:
    print(_.prettify())  # 把排版後的 標籤 印出來
    # <h2 class="large">傑森創工 樹莓派 GPIO擴展板 聯集板 適用 Raspberry Pi 3 1個</h2>
    print("品名 :", _.select("h2")[0].text)  # 尋找標籤標題<h2>
    # same print("品名 :", _.select(".large")[0].text)  # 有點 尋找class="large"

    # <span aria-label="NT$135" class="price ellipsis xlarge">135</span>
    print("價格 :", _.select(".price")[0].text)  # 有點 尋找class="price"
    # same print("價格 :", _.select(".ellipsis")[0].text)  # 有點 尋找class="ellipsis"
    # same print("價格 :", _.select(".xlarge")[0].text)  # 有點 尋找class="xlarge"
    # print("c :", _.select("a")[0].get("href"))
    print("---------------")  # 15個

    cnt += 1
    if cnt > 10:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 32 中時新聞網 焦點新聞\n")

url = "https://www.chinatimes.com/?chdtv"
html_data = requests.get(url)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text.encode("utf-8"), "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# <section class="focus-news">
cc = soup.select(".focus-news")  # 有點 尋找class="focus-news" 焦點新聞
print("共 :", len(cc), "個 focus-news, 焦點新聞 和 會員精選")

for lines in cc:
    print("------------------------------")  # 30個
    print("分類 :", lines.find("header").text.strip())
    print("個數 :", len(lines))
    cnt = 0
    for line in lines.select(".title"):  #  有點 尋找class="title"
        print("---------------")  # 15個
        print("全部 :", line)
        print("文字 :", line.select("a")[0].text)
        print("連結 :", line.select("a")[0]["href"])
        # print("連結 :", line.select("a")[0].get("href")) # same
        cnt += 1
        if cnt > 4:
            break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 中時新聞網

urls = []
url = "https://www.chinatimes.com/realtimenews/?chdtv"  # 中時新聞網

# html_data = requests.get(url)  # same
html_data = requests.get(url, headers=headers)  # same

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text.encode("utf-8"), "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

cc = soup.select(".article-list a")  #  有點 尋找class="article-list a"  ????
print("共 :", len(cc), "個 article-list a")

for d in cc:  # 取得新聞連結
    url = "https://www.chinatimes.com" + d.get("href")
    if (len(url) > 58) and (url not in urls):
        urls.append("https://www.chinatimes.com" + d.get("href"))

print("共 :", len(urls), "個新聞連結")

cnt = 1
for url in urls:  # 逐一取得新聞
    print("url :", url)
    html_data = requests.get(url)
    soup = BeautifulSoup(html_data.text, "html.parser")
    # print(soup.prettify())  # 把排版後的 html 印出來
    # <h1 class="article-title">陸93閱兵後民調變了！近6成支持交流避戰、僅4成信美軍會出兵</h1>
    print("找全部的標題<h1>")
    all_links = soup.find_all("h1")  # 取得 全部 <a></a>
    for link in all_links:
        print(link)
        href = link.get("href")  # 讀取 href 屬性內容
        print(href)
        # 判斷內容是否為非 None，並且開頭文字是 https://
        if href != None and href.startswith("https://"):
            print(href)

    cc = soup.select(".article-body p")  # 新聞內容  # 有點 尋找class="article-body p" ????
    # print("取得新聞內容", cc)
    print("處理第 {} 則新聞".format(cnt))

    cnt += 1
    if cnt > 3:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 35 抓圖片範例 合併根目錄位址")

# 星座屋
url = "http://www.xzw.com/fortune/"

soup = get_soup_from_url(url)
# print(soup.prettify())  # 把排版後的 html 印出來
print("---------------")  # 15個
print("找下一個內容分區元素<div> + 條件")
constellation = soup.find("div", id="list")  # 唯一識別碼(id)
# print(constellation.prettify())  # 把排版後的 html 印出來
print("---------------")  # 15個
cons = constellation.find("div", "alb").find_all("div")  # 取得 全部 <div></div>
# print(cons)  # 把排版後的 html 印出來
print("---------------")  # 15個
print("共 :", len(cons), "個, 分別是 :")
for _ in cons:
    # print(_)
    print("星座 :", _.strong.text)
    print("日期 :", _.small.text)
    print("運勢 :", _.text)
    print("網址 :", _.a["href"])
    print("---------------")  # 15個

pict_url = "http://www.xzw.com"
photos = []
for con in cons:
    print("---------------")  # 15個
    # print(con)
    print("星座 :", con.strong.text)
    print("整體運勢 :", soup.find("p").text)
    pict = con.a.img["src"]
    print("圖片位址 :", pict)
    photos.append(pict_url + pict)

print("------------------------------")  # 30個

print("共 :", len(photos), "個, 分別是 :")

for photo in photos:  # 迴圈下載圖片與儲存
    print(photo)
    html_data = requests.get(photo)  # 下載圖片
    html_data.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception

    # os.path.basename(url)  # 取出路徑中的檔案名稱
    img_filename = os.path.join(download_foldername, os.path.basename(photo))

    fp = open(img_filename, "wb")  # 指定開啟檔案路徑
    fp.write(html_data.content)  # 將html_data.content二進位內容寫入為本地檔案
    fp.close()
    print("已存檔 :", img_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 全球貨幣匯率
url = "http://www.stockq.org/market/currency.php"
tables = pd.read_html(url)  # 讀取全球匯率行情表

# 讀出來的資料不對, 數字不見了

print(len(tables))
print(type(tables))  # 列出資料型態
# print(tables)  # 列出匯率的串列內容

# 找到7個表格, 但是只有一個是有用的
print("tables共 :", len(tables), "個, 分別是 :")
idx = 0
for currency in tables:
    if idx == 5:
        print("第", idx, "個表格")
        print(type(currency))
        print(len(currency))
        print(currency.head())
        print(currency[3])
    idx += 1

currency = tables[5]  # 讀取特定表格

# 前兩列是不要的
currency = currency.drop(currency.index[[0, 1]])  # 拋棄前2列

# 建立df標題
currency.columns = ["貨幣", "匯率", "漲跌", "比例", "台北"]  # 建立 欄 標題
currency.index = range(len(currency.index))  # 建立 列 標題, 重新建立編號

print("全球貨幣匯率")
print(currency)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

#  TIOBE, 裡面有4個表格
url = "https://www.tiobe.com/tiobe-index/"
tables = pd.read_html(url, header=0, keep_default_na=False)

print("table共 :", len(tables), "個, 分別是 :")
idx = 1
for table in tables:
    print("第", idx, "個表格")
    print(type(table))
    print(len(table))
    print(table)
    idx += 1

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 分別從HTML和CSV讀取空氣數據資料

# 從網站表格引入數據

# 清新空气--PM2.5和空气质量指数(AQI)实时查询
# http://www.86pm25.com/

# 杭州PM2.5 及 杭州空气质量指数(AQI)
url = "http://www.86pm25.com/city/hangzhou.html"  # 杭州

tables = pd.read_html(url)  # 直接讀取網頁中的表格至df

print("table共 :", len(tables), "個, 分別是 :")
idx = 1
for table in tables:
    print("第", idx, "個表格")
    print(type(table))
    print(len(table))
    print(table)
    idx += 1

data = tables[0]  # 取出第0個表格

print("原始資料")
print(data)

print("---------------")  # 15個

print("刪除不要的東西")
data.drop(labels=["污染等级"], axis="columns")  # 沒效, 也不是簡體字, 英文也不行

print(data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 43")
print("將網頁上的資料存成csv檔")

print("新北市不動產仲介經紀商業同業公會網站")

csv_filename = "tmp_新北市仲介.csv"
fp = open(csv_filename, "w", encoding="utf-8-sig")
writer = csv.writer(fp)

httphead = "https://www.taiwanhouse.org.tw/a/table_blogs/index/21654"

# 根據新北市不動產仲介經紀商業同業公會網站會員介紹首頁
# 與其後各頁差異，根據頁面規則涵蓋需要抓取頁面
# 資料抓前 N 頁
N = 3
N = 1
for i in range(1, N + 1):
    print("第", i, "頁")
    if i == 1:
        htmlname = httphead
    else:
        htmlname = httphead + "?page=" + str(i)

    print(htmlname)

    soup = get_soup_from_url(htmlname)
    print(soup.prettify())  # 把排版後的 html 印出來

    count = 0

    cc = soup.find("table").find("table").findAll("tr")  # 抓取網頁資料

    for single_tr in cc:
        if count == 0:
            cell = single_tr.findAll("th")  # 處理表頭
            F0 = cell[0].contents  # 公司名稱
            F1 = cell[1].contents  # 負責人
            F2 = cell[2].contents  # 會員代表
            F3 = cell[3].contents  # 公司電話
            F4 = cell[4].contents  # 公司住址
        else:
            cell = single_tr.findAll("td")  # 處理表格中資料
            F0 = cell[0].a.string  # 公司名稱
            F1 = cell[1].a.string  # 負責人
            F2 = cell[2].a.string  # 會員代表
            F3 = cell[3].a.string  # 公司電話
            F4 = cell[4].a.string  # 公司住址

        data = [[F0, F1, F2, F3, F4]]
        print(F0, F1, F2, F3, F4)

        if i == 1:  # 第一頁
            writer.writerows(data)  # 逐行寫入csv檔案
        elif i > 1 and count > 0:  # 第一頁以後
            writer.writerows(data)  # 逐行寫入csv檔案

        count = count + 1

        if count > 20:
            break

fp.close()

print("已存檔 :", csv_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 36 巴哈姆特 + headers")

# 獲取網頁內容 巴哈姆特 必須使用headers
url = "https://acg.gamer.com.tw/billboard.php?t=2&p=Android"

html_data = requests.get(url, headers=headers)
html_data.encoding = "UTF-8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

print("找三層")
# 先找 <div class="ACG-mainbox1">
# 再找 <h1 class="ACG-maintitle">
# 再找 <a>
tag = soup.find(class_="ACG-mainbox1").find(class_="ACG-maintitle").find("span")
print("內容 :", tag.text)
print("內容 :", tag.string)

tag = soup.find(class_="ACG-mainbox1").find(class_="ACG-maintitle").find("a")
print("內容 :", tag.text)
print("內容 :", tag.string)

print("------------------------------")  # 30個

print("找一層, 再從裡面取資料")
# 找全部的 <div class="ACG-mainbox1">
cc = soup.findAll(class_="ACG-mainbox1")
for game in cc:
    print("---------------")  # 15個
    # print(game)
    print("名次 :", game.find(class_="ACG-mainumber").string)
    print("名稱 :", game.find(class_="ACG-maintitle").find("a").string)

print("------------------------------------------------------------")  # 60個

# 獲取網頁內容 巴哈姆特 必須使用headers
url = "https://acg.gamer.com.tw/billboard.php?t=2&p=iOS"
html_data = requests.get(url, headers=headers)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# 找到所有遊戲排名標題的標籤
print("找全部的內容分區元素<div> + 條件")
games = soup.find_all("div", {"class": "ACG-mainbox2"})

# 顯示遊戲排名標題
for game in games:
    print("---------------")  # 15個
    # print(game)
    print("名次 :", game.find(class_="ACG-mainumber").string)
    print("名稱 :", game.find(class_="ACG-maintitle").find("a").string)
    print("全部 :", game.text.strip())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 加了 headers 也無法讀取

print("BeautifulSoup 測試 46 NG")

# 指定url變數為「Dcard熱門文章」網頁的網址
url = "https://www.dcard.tw/f"
# html_data = requests.get(url)
html_data = requests.get(url, headers=headers)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")
# soup = get_soup_from_url(url)
# print(soup.prettify())  # 把排版後的 html 印出來

# 取得所有文章程式碼
print("找全部的xx<article>")
listItems = soup.find_all("article", "sc-1v1d5rx-0 lmtfq")

for item in listItems:
    time = item.find_all("span", "sc-6oxm01-2 hiTIMq")[2]  # 發文時間
    print("發文時間:", time.text)
    print("文章標題:", item.h2.text)  # 文章標題
    URl = item.find("a").get("href")  # 文章網址
    print("文章網址: https://www.dcard.tw" + URl)
    print("=" * 70)

print("取得文章數量 共 :", len(listItems))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 60")

# 馬丁路德 I have a dream
# Martin Luther King Jr.'s 1962 Speech.html
# url = "http://www.analytictech.com/mb021/mlk.htm"

# 讀取本地檔案
html_filename = "data/Martin Luther King Jr.'s 1962 Speech.html"
string_html_data = read_local_html_file(html_filename)

soup = BeautifulSoup(string_html_data, "html.parser")
# print(soup.prettify())  # 把排版後的 html 印出來

cc = soup.find_all("p")

p_elems = []

for element in cc:
    p_elems.append(element.text)

print(len(p_elems))

print("------------------------------")  # 30個

# re 的使用

speech = " ".join(p_elems)  # 將段落內容串在一起

speech = re.sub("\s+", " ", speech)  # 刪除多餘的空格

speech_edit = re.sub("[^a-zA-Z]", " ", speech)  # 移除非字母內容

print(speech_edit)

# 提取所有文本
chinese_text = "".join([p.get_text() for p in soup.find_all("p")])

# 保存中文文本到文件
txt_filename = "tmp_chinese_txt.txt"
with open(txt_filename, "a+", encoding="utf-8") as fp:
    fp.write(chinese_text)

print("已存檔 :", txt_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://zh.wikipedia.org/zh-tw/愛因斯坦"
# url = "https://zh.wikipedia.org/zh-tw/%E9%98%BF%E5%B0%94%E4%BC%AF%E7%89%B9%C2%B7%E7%88%B1%E5%9B%A0%E6%96%AF%E5%9D%A6"
url = (
    "https://zh.wikipedia.org/wiki/%E6%B2%83%E4%BC%A6%C2%B7%E5%B7%B4%E8%8F%B2%E7%89%B9"
)

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.142 Safari/537.36"
}

# 不使用 headers, 不能抓
# html_data = requests.get(url) # 403 Forbidden

# 使用 headers, 可以抓
html_data = requests.get(url, headers=headers)

print("網頁程式碼：%s" % (html_data.text))

print("HTTP狀態碼 :", html_data.status_code)

if html_data.status_code == 200:
    print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

cc = soup.find_all("p")  # 找全部的段落<p>

show_bs4_data(cc)

print("共 :", len(cc), "個, 分別是 :")
print("---------------")  # 15個
cnt = 0
for _ in cc:
    # print("全部 :", _)
    # print("內容 :", _.text)
    if _.a == None:
        continue
    print("內容 :", _.a.text)  # 每個段落 裡面的超連結<a>的內容
    print("---------------")  # 15個
    cnt += 1
    if cnt > 4:
        break

print("------------------------------")  # 30個

print("找出包含關鍵字的段落<p>")
keyword = "原子"
cnt = 0
for p in cc:
    # if keyword in p.text[0:10]:
    if keyword in p.text:
        print(p.text)
        print("---------------")  # 15個
        cnt += 1
        if cnt > 4:
            break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("專項")
print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個
# 台灣水庫即時水情 water.taiwanstat.com
print("------------------------------------------------------------")  # 60個

print("台灣水庫即時水情")
url = "https://water.taiwanstat.com/"  # 台灣水庫即時水情

html_data = requests.get(url)  # 取得網頁內容
html_data.encoding = "utf-8"  # 網頁編碼模式  # 因為該網頁編碼為 utf-8，加上 .encoding 避免亂碼

print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

# NG print(html_data.json())  # html_data轉成json格式

soup = BeautifulSoup(html_data.text, "html.parser")  # 使用 html.parser 解析器
# print(soup.prettify())  # 把排版後的 html 印出來

# 取得所有 class 為 reservoir 的 tag
reservoir = soup.select(".reservoir")  # 有點 尋找class="reservior"

for cc in reservoir:
    # print(cc)
    # 取得內容的 class 為 name 的 div 文字
    print(cc.find("div", class_="name").get_text(), end="\t")
    print(cc.find("div", class_="volumn").get_text(), end="\n")

print("------------------------------------------------------------")  # 60個
# www.books.com.tw
print("------------------------------------------------------------")  # 60個

# 博客來-中文書>暢銷榜
url = "https://www.books.com.tw/web/sys_saletopb/books/19/?loc=P_0002_020"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    "AppleWebKit/537.36 (KHTML, like Gecko)"
    "Chrome/63.0.3239.132 Safari/537.36"
}

print("------------------------------------------------------------")  # 60個
# www.books.com.tw
print("------------------------------------------------------------")  # 60個

# 博客來寵物電子書
url = "https://www.books.com.tw/web/sys_cebbotm/cebook/1003/?loc=P_0001_2_003"
soup = get_soup_from_url(url)
print(soup.prettify())  # 把排版後的 html 印出來

print("找全部的內容分區元素<div> + 條件")
listAll = soup.find_all("div", class_="item")  # 取得<div class="item">標籤的內容

print("共 :", len(listAll), "個, 分別是 :")
cnt = 0
for book in listAll:  # 將資料利用迴圈依序解析
    listClass = book.get("class")  # 傳回目前標籤的類別資訊
    if len(listClass) == 2:  # ["item", "clearfix"]總數為2，即目前有兩個類別
        if listClass[1] == "clearfix":  # 遇到clearfix類別時，跳出本次迴圈
            continue
    print((book.find("h4").find("a").text))  # 搜尋第一個<h4>內的第一個<a>標籤，即書名
    cnt += 1
    if cnt > 10:
        break

print("------------------------------")  # 30個

# 取得書名
listName = soup.select("div.item>div.msg>h4>a")  # 根據路徑擷取<a>標籤，並指定給listName串列

# 取得價格
listPrice = soup.select("li.set2")  # 取得套用set2類別的<li>標籤，並指定給listPrice串列

print("listName 共 :", len(listName), "個, 分別是 :")
print("listPrice共 :", len(listPrice), "個, 分別是 :")
for i in range(0, len(listName) // 10):  # 使用迴圈逐一印出書名與書價
    print("%s  %s" % (listName[i].text, listPrice[i].text))

print("------------------------------")  # 30個

# 分別取的商品名稱以及價格標籤，並指定給對應串列
# 取得書名
listName = soup.select("div.item>div.msg>h4>a")
# 取得出版社
listPress = soup.select("li.info>span>a")
# 取得價格
listPrice = soup.select("li.set2")

for i in range(0, len(listName) // 10):
    print("書名   :", listName[i].text)
    print("出版社 :", listPress[i].text)
    # print(listPrice[i].text)
    Price = listPrice[i].text.split("：")[1].split("元")[0].split("折")[-1]
    print("價格   :", Price)
    print("---------------")  # 15個

print("---------------")  # 15個

# 將listName與listPirce串列的資料依序存入booklist.csv檔中
csv_filename = "tmp_booklist.csv"
fp = open(csv_filename, "w", encoding="utf-8-sig", newline="")  # 這樣才不會多一行空白
writer = csv.writer(fp)
writer.writerow(["書名", "出版社", "價格"])
for i in range(0, len(listName)):
    # 分析價格內容，只擷取數字部分
    Price = listPrice[i].text.split("：")[1].split("元")[0].split("折")[-1]
    # 使用text屬性，將標籤內的資料寫入csv檔中
    writer.writerow([listName[i].text, listPress[i].text, Price])
    # print(listName[i].text, listPress[i].text, Price)
fp.close()

print("已存檔 :", csv_filename)

print("------------------------------")  # 30個

print("下載網站圖片")

imglist = soup.select("div.item>a>img")  # 擷取有圖片網址的<img>標籤
print("共 :", len(imglist), "個, 分別是 :")

for img in imglist:
    pass
    # print(img)
    img_url = img["src"]  # = img.get("src")
    # img_url = img["src"]  # = img.get("src")
    print("圖片連結 :", img)
    # 使用split()方法解析網址
    src = img.get("src")
    img_url = src.split("=")[1].split("&")[0]

print("執行完畢")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def showpage(url, kind):
    print("showpage, url  :", url)
    print("showpage, kind :", kind)
    soup = get_soup_from_url(url)
    # 近期新書、在 class="mod type02_m012 clearfix" 中
    res = soup.find_all("div", {"class": "mod type02_m012 clearfix"})[0]
    items = res.select(".item")  # 所有 item  # 有點 尋找class="item"
    n = 0  # 計算該分頁共有多少本書
    print("共 :", len(items), "個, 分別是 :")
    for item in items:
        print(item)
        msg = item.select(".msg")[0]  # 有點 尋找class="msg"
        # src = item.select("a img")[0]["src"]
        title = msg.select("a")[0].text  # 書名
        # img_url = src.split("?i=")[-1].split("&")[0]  # 圖片網址
        author = msg.select("a")[1].text  # 作者
        publish = msg.select("a")[2].text  # 出版社
        date = msg.find("span").text.split("：")[-1]  # 出版日期
        onsale = item.select(".price .set2")[
            0
        ].text  # 優惠價  # 有點 尋找class="price .set2" ????
        content = (
            item.select(".txt_cont")[0].text.replace(" ", "").strip()
        )  # 內容  # 有點 尋找class="txt_cont"
        # 將資料加入 list1 串列中
        # listdata = [kind, title, img_url, author, publish, date, onsale, content]
        # list1.append(listdata)
        print("\n分類：" + kind)
        print("書名：" + title)
        # print("圖片網址：" + img_url)
        print("作者：" + author)
        print("出版社：" + publish)
        print("出版日期：" + date)
        print(onsale)  # 優惠價
        print("內容：" + content)
        n += 1
        print("n=", n)
        if n > 2:
            break


def twobyte(kindno):
    if kindno < 10:
        kindnostr = "0" + str(kindno)
    else:
        kindnostr = str(kindno)
    return kindnostr


print("------------------------------")  # 30個

list1 = []
kindno = 1  # 要下載的分類，預設為第1分類：文學小說
homeurl = "https://www.books.com.tw/web/books_nbtopm_01/?o=5&v=1"

mode = "?o=5&v=1"  # 顯示模式：直式  排序依：暢銷度
url = "https://www.books.com.tw/web/books_nbtopm_"

# NG 直接抓資料
# soup = get_soup_from_url(homeurl)

# NG 會遇到機器人檢查
html_data = requests.get(homeurl, headers=headers)  # 取得網頁內容

soup = BeautifulSoup(html_data.text, "html.parser")  # 解析原始碼
print(soup.prettify())  # 把排版後的 html 印出來

""" 無法繼續
# 中文書新書分類，取得分類資訊
# res = soup.find("div", {"class": "mod_b type02_l001-1 clearfix"})  # same
res = soup.find("div", class_="mod_b type02_l001-1 clearfix")
print("共 :", len(res), "個, 分別是 :")

hrefs = res.select("a")  # 選全部的超連結<a>

# kindno = int(input("請輸入要下載的分類："))
kindno = 1  # 要下載的分類，預設為第1分類：文學小說

if 0 < kindno <= len(hrefs):
    print("cccc")
    kind = hrefs[kindno - 1].text  # 分類名稱
    print("下載的分類編號：{}   分類名稱：{}".format(kindno, kind))
    # 下載指定的分類
    kindurl = url + twobyte(kindno) + mode  # 分類網址
    print(kindurl)
    print("showkind, url  :", kindurl)
    print("showkind, kind :", kind)
    soup = get_soup_from_url(kindurl)
    try:
        pages = int(
            soup.select(".cnt_page span")[0].text
        )  # 該分類共有多少頁  # 有點 尋找class="cnt_page span" ????
        print("共有", pages, "頁")
        for page in range(1, pages + 1):
            pageurl = kindurl + "&page=" + str(page).strip()
            print("第", page, "頁", pageurl)
            if page == 1:  # 只看第1頁
                showpage(pageurl, kind)
    except:  # 沒有分頁的處理
        print("XXXXXXX 沒有分頁的處理")
        # showpage(kindurl, kind)

    listtitle = ["分類", "書名", "圖片網址", "作者", "出版社", "出版日期", "優惠價", "內容"]
    print(listtitle)
    for item1 in list1:  # 資料
        print(item1)
else:
    print("分類不存在!")
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("比較使用 headers 抓取網站資料")

#  momo 網站 無 headers, 不可抓取

url = "https://www.momoshop.com.tw/search/"

url_new = url + "searchShop.jsp?keyword=NBA"
print(url_new)

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    "AppleWebKit/537.36 (KHTML, like Gecko)"
    "Chrome/63.0.3239.132 Safari/537.36"
}

print("------------------------------")  # 30個

print("無 headers, 抓取 momo 網站")
html_data = requests.get(url_new)

if html_data.status_code == requests.codes.ok:
    html_data.encoding = "utf-8"
    print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容
else:
    print("HTTP請求錯誤..." + url)

print("------------------------------")  # 30個

print("使用 headers, 抓取 momo 網站")

html_data = requests.get(url_new, headers=headers)

if html_data.status_code == requests.codes.ok:
    html_data.encoding = "utf-8"
    print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容
else:
    print("HTTP請求錯誤..." + url)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("使用UserAgent")

print("使用 fake user agent")

from fake_useragent import UserAgent

ua = UserAgent()
headers = {"user-agent": ua.random}

print(ua.ie)
print(ua.google)
print(ua.firefox)
print(ua.safari)
print(ua.random)

print("------------------------------")  # 30個

# 不使用 UserAgent 連接 momo 購物網

url = "https://www.momoshop.com.tw/main/Main.jsp"
html_data = requests.get(url)
print("HTTP狀態碼 :", html_data.status_code)
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

print("---------------")  # 15個

# 使用 UserAgent 連接 momo 購物網

from fake_useragent import UserAgent

ua = UserAgent()
headers = {"user-agent": ua.random}

url = "https://www.momoshop.com.tw/main/Main.jsp"
html_data = requests.get(url, headers=headers)
print("HTTP狀態碼 :", html_data.status_code)
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

print("------------------------------")  # 30個

from fake_useragent import UserAgent

ua = UserAgent()
headers = {"user-agent": ua.random}


def proxyGenerator():
    res = requests.get("https://free-proxy-list.net/", headers=headers)
    soup = BeautifulSoup(res.text, "lxml")
    proxies_table = soup.find(id="proxylisttable")  # 唯一識別碼(id)
    proxies = []
    for row in proxies_table.tbody.find_all("tr"):
        proxies.append(
            {
                "http": "http://"
                + row.find_all("td")[0].string
                + ":"
                + row.find_all("td")[1].string,
                "https": "https://"
                + row.find_all("td")[0].string
                + ":"
                + row.find_all("td")[1].string,
            }
        )
    return random.choice(proxies)


for n in range(5):
    proxy = proxyGenerator()
    print(proxy)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" NG
url = "https://irs.thsrc.com.tw/IMINT/"

# 自訂表頭
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3282.186 Safari/537.36"
}
# 自訂表頭
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.114 Safari/537.36"
}

# 將自訂表頭加入 GET 請求中
html_data = requests.get(url, headers=headers)
print(html_data)
print("網頁程式碼：%s" % (html_data.text))
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# product.py

url = "https://data.moa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?IsTransData=1&UnitId=037"
url = "https://data.moa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?FOTT=CSV&IsTransData=1&UnitId=037"
url = "https://data.moa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?FOTT=Xml&IsTransData=1&UnitId=037"
# url = "https://data.coa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx?FOTT=Xml" old

import urllib.request as ur

""" NG
with ur.urlopen(url) as response:
    get_xml = response.read()

data = BeautifulSoup(get_xml, "xml")

field1 = data.find_all("交易日期")
field2 = data.find_all("種類代碼")
field3 = data.find_all("作物代號")
field4 = data.find_all("作物名稱")
field5 = data.find_all("市場代號")
field6 = data.find_all("市場名稱")
field7 = data.find_all("上價")
field8 = data.find_all("中價")
field9 = data.find_all("下價")
fieldA = data.find_all("平均價")
fieldB = data.find_all("交易量")

csv_str = ""
for i in range(0, len(field1)):
    csv_str += "{},{},{},{},{},{},{},{},{},{},{}\n".format(
        field1[i].get_text(),
        field2[i].get_text(),
        field3[i].get_text(),
        field4[i].get_text(),
        field5[i].get_text(),
        field6[i].get_text(),
        field7[i].get_text(),
        field8[i].get_text(),
        field9[i].get_text(),
        fieldA[i].get_text(),
        fieldB[i].get_text(),
    )

csv_filename = "tmp_product.csv"
with open(csv_filename, "w") as fp:
    result = fp.write(csv_str)  # 寫入檔案

print("已存檔 :", csv_filename)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("example ST")
print("------------------------------------------------------------")  # 60個

import urllib.parse
import html5lib


# Yahoo字典 ST
def searchdic(search_word):
    result = ""

    # yahoo字典的網址，可修改網址查詢想要的單字，網址當中的%s為格式化字串
    url = "https://tw.dictionary.search.yahoo.com/search?p=%s" % (search_word)

    print("取得網頁資料 :", url)
    html_data = requests.get(url, headers=headers)  # 用 requests 的 get 方法把網頁抓下來

    print("網頁程式碼：%s" % (html_data.text))

    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if html_data.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url :", html_data.url)
        return None

    """ same
    payload = {'p': search_word}
    html_data = requests.get("https://tw.dictionary.search.yahoo.com/search?", params = payload)
    #相當於寫了 : https://tw.dictionary.search.yahoo.com/search?p=search_word
    """

    if html_data:
        result += "擷取網頁資料 OK\n"
        # print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容
    else:
        print("無法取得網頁資料")
        return None

    soup = BeautifulSoup(html_data.text, "html.parser")
    # soup = BeautifulSoup(html_data.text, "html5lib")   #也可
    # soup = BeautifulSoup(html_data.text, "lxml")   # 指定 lxml 作為解析器
    print(soup.prettify())  # 把排版後的 html 印出來

    sorry_word = soup.find_all("div", class_="w-100p fz-16 va-mid ta-c")
    print("共 :", len(sorry_word), "個, 分別是 :")
    for sw in sorry_word:
        # print(type(sorry_word))
        # print(len(sorry_word))
        for di in sw:
            # print(di.text)
            # result += di.text.replace("\n", "") + "\n"
            if "很抱歉" in di.text:
                return None

    result += "上框\n"
    result += "上框 搜尋英文字 :\n"
    search_word = soup.find_all("span", class_="fz-24 fw-500 c-black lh-24")
    print("共 :", len(search_word), "個, 分別是 :")
    for sw in search_word:
        for di in sw:
            result += di.text.replace("\n", "") + "\n"

    result += "上框 音標 :\n"

    # 音標
    pronunciation = soup.find_all("span", class_="fz-14")
    print("共 :", len(pronunciation), "個, 分別是 :")

    result += "000" + pronunciation[0].text + "\n"  # 第0個是KK音標
    result += "111" + pronunciation[1].text + "\n"  # 第1個是DJ音標

    result += "上框 詞性 :\n"
    divs = soup.find_all("div", "compList mb-25 p-rel")  # 如此可以框選較大範圍之資料 找到較大的區塊包含所有資料
    print("共 :", len(divs), "個, 分別是 :")

    # print(divs)
    for div in divs:
        # print(div)
        for di in div:
            for tt in di.find_all("li"):
                cc = tt.find("div", "pos_button fz-14 fl-l mr-12")
                if cc != None:  # 如果標題包含資料, 印出來
                    result += "詞性\n"
                    result += cc.text.replace("\n", "") + "\n"  # 只是刪除換行符號, 或許不一定有

                dd = tt.find("div", "fz-16 fl-l dictionaryExplanation")
                if dd != None:  # 如果標題包含資料, 印出來
                    result += "解釋\n"
                    result += dd.text.replace("\n", "") + "\n"  # 只是刪除換行符號, 或許不一定有

    result += "中框\n"
    result += "中框 釋義 :\n"

    divs = soup.find_all(
        "div",
        class_="grp grp-tab-content-explanation tabsContent-s tab-content-explanation pt-24 tabActived",
    )  # 如此可以框選較大範圍之資料 找到較大的區塊包含所有資料
    print("共 :", len(divs), "個, 分別是 :")
    # print(divs)

    if divs == []:
        return result

    div1 = divs[0].find_all("div", "compTitle lh-25")
    print("共 :", len(div1), "筆資料")

    div2 = divs[0].find_all("div", "compTextList ml-50")
    print("共 :", len(div2), "筆資料")

    # 依照詞性數量的區塊做迴圈，將一個一個區塊作處理
    length = len(div2)
    print("共 :", length, "個, 分別是 :")
    for nn in range(length):
        """debug
        print(nn)
        print("--------------------")
        print(div1[nn])   # 使用索引值, 只印出text部分
        print("--------------------")
        print(div2[nn])   # 使用索引值, 只印出text部分
        print("--------------------")
        """
        result += "詞性\n"
        result += (
            div1[nn].find("span", "pos_button fz-14").text.replace("\n", "")
        )  # 只是刪除換行符號, 或許不一定有
        result += (
            div1[nn].find("span", "fz-14 va-mid lh-22 ml-5").text.replace("\n", "")
            + "\n"
        )  # 只是刪除換行符號, 或許不一定有

        result += "解釋:\n"
        nnn2 = div2[nn].find_all("span")
        # print(nnn)
        # 這個迴圈將詞性區塊裡的單字意思一個一個抓出來顯示
        # 而每個單字意思及例句都是使用li標籤所包起來，所以將每個li標籤抓出來顯示他的單字意思及例句
        for n in nnn2:
            # print(n)
            for di in n:
                result += di.text.replace("\n", "")
            result += "\n"
    return result


# Yahoo字典 SP

"""test
print("------------------------------")
print("Yahoo字典")
search_word = "coordinate"
#search_word = "英國"
result = searchdic(search_word)
print(result)
print("------------------------------")
print("Yahoo字典")
search_word = "oat"
result = searchdic(search_word)
print(result)
print("------------------------------")
search_word = "英國"
result = searchdic(search_word)
print(result)
print("------------------------------")
"""

while True:
    print()
    search_word = input("請輸入查詢單字 : ")
    if search_word == "":
        continue
    if search_word == "q":
        break

    result = searchdic(search_word)
    if result == None:
        print("找不到 :", search_word)
    else:
        print(result)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 有參數 之 requests.get

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/77.0.3865.120 Safari/537.36"
}

url = "https://www.books.com.tw/web/sys_saletopb/books/19/?loc=P_0002_020"  # old
url = "https://www.books.com.tw/web/sys_saletopb/books/19/?loc=P_0002_021"

html_data = requests.get(url, headers=headers)

print("網頁程式碼：%s" % (html_data.text))

# NG 會遇到機器人檢查
soup = BeautifulSoup(html_data.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

sel = "li.item"
ranking = soup.select(sel)
print("共 :", len(ranking), "個, 分別是 :")

print(ranking)

print()
print()
print()

cnt = 0
for rank, book in enumerate(ranking, 1):
    print(book)
    """
    title = book.h4.a.text
    detail = book.find_all("li")
    author = detail[0].text
    price = detail[1].text
    print(rank, title, author, price)

    print("第{}名".format(rank))
    print(book.h4.a.text)
    detail = book.find_all("a")
    print(detail[0].text)
    print(detail[1].text)
    """
    print("----")
    cnt += 1
    if cnt == 10:
        break

print("Done")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def showbook(url, kind):
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")
    try:
        pages = int(soup.select(".cnt_page span")[0].text)  # 該分類共有多少頁
        print("共 :", len(pages), "個, 分別是 :")
        print("共有", pages, "頁")
        for page in range(1, pages + 1):
            pageurl = url + "&page=" + str(page).strip()
            print("第", page, "頁", pageurl)
            showpage(pageurl, kind)
    except:  # 沒有分頁的處理
        showpage(url, kind)


def showpage(url, kind):
    html = requests.get(url).text
    soup = BeautifulSoup(html, "html.parser")
    # 近期新書、在 class="mod type02_m012 clearfix" 中
    res = soup.find_all("div", {"class": "mod type02_m012 clearfix"})[0]
    print("共 :", len(res), "個, 分別是 :")
    items = res.select(".item")  # 有點 尋找class="item"
    n = 0  # 計算該分頁共有多少本書
    for item in items:
        msg = item.select(".msg")[0]
        src = item.select("a img")[0]["src"]
        title = msg.select("a")[0].text  # 書名
        img_url = src.split("?i=")[-1].split("&")[0]  # 圖片網址
        author = msg.select("a")[1].text  # 作者
        publish = msg.select("a")[2].text  # 出版社
        date = msg.find("span").text.split("：")[-1]  # 出版日期
        onsale = item.select(".price .set2")[0].text  # 優惠價
        content = item.select(".txt_cont")[0].text.replace(" ", "").strip()  # 內容
        # 將資料加入 list1 串列中
        listdata = [kind, title, img_url, author, publish, date, onsale, content]
        list1.append(listdata)
        print("\n分類：" + kind)
        print("書名：" + title)
        print("圖片網址：" + img_url)
        print("作者：" + author)
        print("出版社：" + publish)
        print("出版日期：" + date)
        print(onsale)  # 優惠價
        print("內容：" + content)
        n += 1
        print("n=", n)


def twobyte(kindno):
    if kindno < 10:
        kindnostr = "0" + str(kindno)
    else:
        kindnostr = str(kindno)
    return kindnostr


# 主程式
kindno = 1  # 計算共有多少分類
homeurl = "http://www.books.com.tw/web/books_nbtopm_01/?o=5&v=1"
mode = "?o=5&v=1"  # 顯示模式：直式  排序依：暢銷度
url = "http://www.books.com.tw/web/books_nbtopm_"

# NG 會遇到機器人檢查

html = requests.get(homeurl).text
soup = BeautifulSoup(html, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# 中文書新書分類，算出共有多少分類
res = soup.find("div", {"class": "mod_b type02_l001-1 clearfix"})
""" NG
print("共 :", len(res), "個, 分別是 :")
hrefs = res.select("a")
for href in hrefs:
    kindurl = url + twobyte(kindno) + mode  # 分類網址
    print("\nkindno=", kindno)
    kind = href.text  # 分類
    showbook(kindurl, kind)  # 顯示該分類所有書籍
    kindno += 1
#    if kindno==2: break  # 開發階段

print("------------------------------")  # 30個

# 主程式
list1 = []
kindno = 1  # 計算共有多少分類
homeurl = "http://www.books.com.tw/web/books_nbtopm_01/?o=5&v=1"
mode = "?o=5&v=1"  # 顯示模式：直式  排序依：暢銷度
url = "http://www.books.com.tw/web/books_nbtopm_"
html = requests.get(homeurl).text
soup = BeautifulSoup(html, "html.parser")
# 中文書新書分類，算出共有多少分類
res = soup.find("div", {"class": "mod_b type02_l001-1 clearfix"})
print("共 :", len(res), "個, 分別是 :")

hrefs = res.select("a")
for href in hrefs:
    kindurl = url + twobyte(kindno) + mode  # 分類網址
    print("\nkindno = ", kindno)
    kind = href.text  # 分類
    showbook(kindurl, kind)  # 顯示該分類所有書籍
    kindno += 1

# excel 資料
listtitle = ["分類", "書名", "圖片網址", "作者", "出版社", "出版日期", "優惠價", "內容"]
print(listtitle)  # 標題

for _ in list1:  # 資料
    print(_)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.ptt.cc/bbs/NBA/index6503.html"

DELETED = BeautifulSoup("<a href='Deleted'>本文已刪除</a>", "lxml").a

html_data = requests.get(url)

print("網頁程式碼：%s" % (html_data.text))

if html_data.status_code == requests.codes.ok:
    html_data.encoding = "utf8"
    soup = BeautifulSoup(html_data.text, "lxml")
    # print(soup.prettify())  # 把排版後的 html 印出來

    print("找全部的內容分區元素<div> + 條件")
    tag_divs = soup.find_all("div", class_="r-ent")
    print("共 :", len(tag_divs), "個, 分別是 :")
    cnt = 0
    for tag in tag_divs:
        # print("全部<div> :", tag)
        # <div> 之下 找第一個<a>
        # <a href="/bbs/NBA/M.1797220577.A.EFF.html">生涯第三次對快艇單節全聯盟29隊最多</a>
        # <div class="author">EZ78</div>
        tag_a = tag.find("a") or DELETED
        print("網頁 :", tag_a["href"])
        print("標題 :", tag_a.text)
        print("作者 :", tag.find("div", class_="author").string)
        print("---------------")  # 15個
        cnt += 1
        if cnt > 5:
            break
else:
    print("HTTP請求錯誤..." + url)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 參考 https://ithelp.ithome.com.tw/articles/10186119

print("BeautifulSoup 測試 17 PTT NBA 板")

url = "https://www.ptt.cc/bbs/NBA/index.html"  # PTT NBA 板
html_data = requests.get(url)  # 用 requests 的 get 方法把網頁抓下來

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")  # 指定 lxml 作為解析器
print(soup.prettify())  # 把排版後的 html 印出來

# 用.取
print("抓標籤名 a :", soup.a.name)  # 抓標籤名 a
print("---------------")  # 15個
print("抓 id :", soup.a["id"])  # 抓<a></a>的 id 名稱
print("------------------------------")  # 30個
print("內容 :", soup.a.string)
print("------------------------------")  # 30個

print("搜尋, find() / find_all()")

print("找下一個內容分區元素<div> + 條件 1")
cc = soup.find("div", class_="r-ent")
print("共 :", len(cc), "個, 分別是 :")
for _ in cc:
    print(_)
    print(_.text)
    print("---------------")  # 15個

print("------------------------------")  # 30個

print("找全部的內容分區元素<div> + 條件 2")
posts = soup.find_all("div", class_="r-ent")
print("共 :", len(posts), "個, 分別是 :")
# print(posts)

print("------------------------------")  # 30個

author_ids = []  # 建立一個空的 list 來放置作者 id
print("找全部的內容分區元素<div> + 條件 3")
posts = soup.find_all("div", class_="r-ent")
for post in posts:
    author_ids.extend(post.find("div", class_="author"))
    print("---------------")  # 15個

print(author_ids)

print("------------------------------")  # 30個

print("接下來我們把推文數，文章標題與發文日期一起寫進去。")

author_ids = []  # 建立一個空的 list 來放作者 id
recommends = []  # 建立一個空的 list 來放推文數
post_titles = []  # 建立一個空的 list 來放文章標題
post_dates = []  # 建立一個空的 list 來放發文日期

print("找全部的超連結<a> + 條件")
posts = soup.find_all("div", class_="r-ent")
print("共 :", len(posts), "個, 分別是 :")

for post in posts:
    try:
        author_ids.append(post.find("div", class_="author").string)
    except:
        author_ids.append(np.nan)
    try:
        post_titles.append(post.find("a").string)
    except:
        post_titles.append(np.nan)
    try:
        post_dates.append(post.find("div", class_="date").string)
    except:
        post_dates.append(np.nan)

# 推文數藏在 div 裡面的 span 所以分開處理
print("找全部的內容分區元素<div> + 條件 4")
recommendations = soup.find_all("div", class_="nrec")
for recommendation in recommendations:
    try:
        recommends.append(int(recommendation.find("span").string))
    except:
        recommends.append(np.nan)

print("author_ids :", author_ids)
print("recommends :", recommends)
print("post_titles :", post_titles)
print("post_dates :", post_dates)

print("------------------------------")  # 30個

# 檢查結果都沒有問題之後，那我們就可以把這幾個 list 放進 dictionary 接著轉換成 data frame 了。

author_ids = []  # 建立一個空的 list 來放作者 id
recommends = []  # 建立一個空的 list 來放推文數
post_titles = []  # 建立一個空的 list 來放文章標題
post_dates = []  # 建立一個空的 list 來放發文日期

print("找全部的內容分區元素<div> + 條件 5")
posts = soup.find_all("div", class_="r-ent")
print("共 :", len(posts), "個, 分別是 :")

for post in posts:
    try:
        author_ids.append(post.find("div", class_="author").string)
    except:
        author_ids.append(np.nan)
    try:
        post_titles.append(post.find("a").string)
    except:
        post_titles.append(np.nan)
    try:
        post_dates.append(post.find("div", class_="date").string)
    except:
        post_dates.append(np.nan)

# 推文數藏在 div 裡面的 span 所以分開處理
print("找全部的內容分區元素<div> + 條件 6")
recommendations = soup.find_all("div", class_="nrec")
for recommendation in recommendations:
    try:
        recommends.append(int(recommendation.find("span").string))
    except:
        recommends.append(np.nan)

ptt_nba_dict = {
    "author": author_ids,
    "recommends": recommends,
    "title": post_titles,
    "date": post_dates,
}

ptt_nba_df = pd.DataFrame(ptt_nba_dict)
print("ptt_nba_df :", ptt_nba_df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# PTT 八卦版
url = "https://www.ptt.cc/bbs/Gossiping/index.html"

# 不使用  cookies 也可以抓網頁
html_data = requests.get(url=url, cookies=cookies)
html_data = requests.get(url=url, cookies=cookies)
html_data = requests.get(url=url)
html_data.encoding = "utf8"
html_data.encoding = "utf-8"  # 避免中文亂碼

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")

print("找全部的內容分區元素<div> + 條件 7")
tag_divs = soup.find_all("div", class_="r-ent")
for tag in tag_divs:
    if tag.find("a"):  # 是否有<a>標籤
        tag_a = tag.find("a")
        print("網頁 :", tag_a["href"])
        print("標題 :", tag_a.text)
        print("作者 :", tag.find("div", class_="author").string)
        print("---------------")  # 15個

soup = BeautifulSoup(html_data.text, "html.parser")

print("找全部的內容分區元素<div> + 條件 8")
titles = soup.find_all("div", class_="title")  # 取得 class 為 title 的 div 內容
for title in titles:
    if title.find("a") != None:  # 判斷如果不為 None
        print(title.find("a").get_text())  # 取得 div 裡 a 的內容，使用 get_text() 取得文字
        print(url + title.find("a")["href"], end="\n\n")  # 使用 ["href"] 取得 href 的屬性
        print("全部<div> :", title)
        print("全部<a>   :", title.a)
        print("內容 :", title.a.text)
        print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 目標url網址
url = "https://www.ptt.cc"
MAX_PUSH = 50
TOPIC = "Gossiping"
# TOPIC = "NBA"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    "AppleWebKit/537.36 (KHTML, like Gecko)"
    "Chrome/63.0.3239.132 Safari/537.36"
}

# 這兩個網站, 沒有用headers和cookies, 看起來也OK


def parse_html(html_data):
    if html_data.status_code == requests.codes.ok:
        html_data.encoding = "utf8"
        print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容
        soup = BeautifulSoup(html_data.text, "lxml")
    else:
        print("HTTP請求錯誤..." + url)
        soup = None
    return soup


def get_articles(soup, date):
    articles = []
    # 取得上一頁的超連結
    print("找下一個內容分區元素<div> + 條件 10")
    paging_div = soup.find("div", class_="btn-group btn-group-paging")
    print("共 :", len(paging_div), "個, 分別是 :")

    print("找全部的超連結<a> +  條件")
    paging_a = paging_div.find_all("a", class_="btn")
    prev_url = paging_a[1]["href"]

    print("找全部的內容分區元素<div> + 條件 11")
    tag_divs = soup.find_all("div", class_="r-ent")
    print("共 :", len(tag_divs), "個, 分別是 :")
    print(tag_divs)
    cnt = 0
    for tag in tag_divs:
        cnt += 1
        if cnt > 5:
            break
        print("---------------gggg", date)  # 15個
        print(tag)
        # 判斷文章的日期
        if tag.find("div", class_="date").text.strip() == date:
            print("ddddddd")
            push_count = 0  # 取得推文數
            push_str = tag.find("div", class_="nrec").text
            if push_str:
                try:
                    push_count = int(push_str)  # 轉換成數字
                except ValueError:  # 轉換失敗，可能是"爆"或 "X1","X2"
                    if push_str == "爆":
                        push_count = 99
                    elif push_str.startswith("X"):
                        push_count = -10
            print("取得推文數 :", push_count)
            # 取得貼章的超連結和標題文字
            if tag.find("a"):  # 有超連結，表示文章存在
                href = tag.find("a")["href"]  # 輸出第一個 a tag 的 href 屬性內容
                title = tag.find("a").text
                author = tag.find("div", class_="author").string
                articles.append(
                    {
                        "title": title,
                        "href": href,
                        "push_count": push_count,
                        "author": author,
                    }
                )
                print("articles 加入 :", title, href, push_count, author)
    print("---------------")  # 15個
    return articles, prev_url


def save_to_json(articles, file):
    print("今天總共有: " + str(len(articles)) + " 篇文章")
    threshold = MAX_PUSH
    print("熱門文章(> %d 推): " % (threshold))
    for item in articles:  # 顯示熱門文章清單
        if int(item["push_count"]) > threshold:
            print(item["title"], item["href"], item["author"])
    with open(file, "w", encoding="utf-8") as fp:  # 寫入JSON檔案
        json.dump(articles, fp, indent=2, sort_keys=True, ensure_ascii=False)


def web_scraping_bot(url):
    print("網址 :", url)
    articles = []
    cc = requests.get(url, headers=headers, cookies=cookies)
    soup = parse_html(cc)
    if soup:
        # 取得今天日期, 去掉開頭"0"符合PTT的日期格式
        today = time.strftime("%m/%d").lstrip("0")
        print("today :", today)
        # 取得目前頁面的今日文章清單
        current_articles, prev_url = get_articles(soup, today)
        print("type :", type(current_articles))
        print("len  :", len(current_articles))
        print("current_articles :", current_articles)
        print("取得上一頁的url :", prev_url)
        articles += current_articles

        for current_article in current_articles:
            print(type(current_article))
            print(current_article)
            # articles += current_article
            print("---------------")  # 15個

        """ NG 要找下一頁的 有問題
        articles += current_articles
        while current_articles:
            articles += current_articles
            print("等待2秒鐘...")
            time.sleep(2)
            # 剖析上一頁繼續尋找是否有今日的文章
            cc = requests.get(url + prev_url, headers=headers, cookies=cookies)
            soup = parse_html(cc)
            current_articles, prev_url = get_articles(soup, today)
        """
    return articles


url = url + "/bbs/" + TOPIC + "/index.html"
print("網址 :", url)

articles = web_scraping_bot(url)
for item in articles:
    print(item)
    print("---------------")  # 15個

print("articles 存成 json檔案")
save_to_json(articles, "tmp_articles.json")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 1a 使用 cookie/headers")

print("PTT 八卦版, 有阻擋")

url = "https://www.ptt.cc/bbs/Gossiping/index.html"

print("無 cookies, 抓不到")
html_data = requests.get(url)
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

print("------------------------------")  # 30個

print("有 cookies, 也抓不到")
cookies = {"over18": "1"}
html_data = requests.get(url, cookies=cookies)
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

print("------------------------------")  # 30個

my_headers = {"cookie": "over18=1"}  # cookie設定

response = requests.get(url, headers=my_headers)  # 放在headers欄位中傳送
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

soup = BeautifulSoup(response.text, "html.parser")  # 解析原始碼
print(soup.prettify())  # 把排版後的 html 印出來

# 找<div>, class是"title"
# <div class="title"><a href="/bbs/Gossiping/M.1797398057.A.87A.html">[問卦] 有沒有小米義式咖啡機的八卦</a></div>
titles = soup.find_all("div", class_="title")  # 文章標題
print("共 :", len(titles), "個, 分別是 :")

for title in titles:
    if title.find("a") != None:  # 判斷如果不為 None
        print("標題 :", title.text.strip())
        # print(title.find("a").get_text())  # 取得 div 裡 a 的內容，使用 get_text() 取得文字
        print(url + title.find("a")["href"])  # 使用 ["href"] 取得 href 的屬性
        # print("全部<div> :", title)
        # print("全部<a>   :", title.a)
        # print("內容 :", title.a.text)
        print("---------------")  # 15個
    else:
        print("XXXXXXX")

print("------------------------------")  # 30個

print("BeautifulSoup 測試 1b 使用 session")

# post要傳的資料
payload = {"from": "/bbs/Gossiping/index.html", "yes": "yes"}

rs = requests.session()  # 用session紀錄此次使用的cookie
response = rs.post("https://www.ptt.cc/ask/over18", data=payload)  # post傳遞資料
response = rs.get(url)  # 再get一次PTT八卦板首頁
print("status_code :", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
titles = soup.find_all("div", class_="title")  # 文章標題
print("共 :", len(titles), "個, 分別是 :")
for title in titles:
    print("標題 :", title.text.strip())

print("------------------------------")  # 30個

print("BeautifulSoup 測試 1c")

# PTT 八卦版
url = "https://www.ptt.cc/bbs/Gossiping/index.html"

payload = {"from": url, "yes": "yes"}
headers = {
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_3) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/56.0.2924.87 Safari/537.36"
}
rs = requests.Session()
rs.post("https://www.ptt.cc/ask/over18", data=payload, headers=headers)
res = rs.get(url, headers=headers)

soup = BeautifulSoup(res.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

items = soup.select(".r-ent")  # 有點 尋找class="r-ent"
for item in items:
    print("標題 :", item.select(".title")[0].text.strip())
    print("作者 :", item.select(".author")[0].text.strip())
    print("---------------")  # 15個

print("------------------------------")  # 30個

# post要傳的資料
payload = {"from": "/bbs/Gossiping/index.html", "yes": "yes"}

# 用session紀錄此次使用的cookie
rs = requests.session()
# post傳遞資料
response = rs.post("https://www.ptt.cc/ask/over18", data=payload)
# 再get一次PTT八卦板首頁

# PTT 八卦版
url = "https://www.ptt.cc/bbs/Gossiping/index.html"
response = rs.get(url)
print("status_code :", response.status_code)

root = BeautifulSoup(response.text, "html.parser")
titles = root.find_all("div", class_="title")  # 文章標題
for title in titles:
    page_url = "https://www.ptt.cc" + title.a["href"]
    print(page_url)
    response = rs.get(page_url)
    result = BeautifulSoup(response.text, "html.parser")
    main_content = result.find("div", id="main-content")  # 唯一識別碼(id)
    article_info = main_content.find_all("span", class_="article-meta-value")
    if len(article_info) != 0:
        author = article_info[0].string  # 作者
        title = article_info[2].string  # 標題
        time = article_info[3].string  # 時間
    else:  # 避免有沒有資訊的狀況
        author = "無"  # 作者
        title = "無"  # 標題
        time = "無"  # 時間
    # print(author + " " + title + " " + time)
    # 將整段文字內容抓出來
    all_text = main_content.text
    # 以--切割，抓最後一個--前的所有內容
    pre_texts = all_text.split("--")[:-1]
    # 將前面的所有內容合併成一個
    one_text = "--".join(pre_texts)
    # 以\n切割，第一行標題不要
    texts = one_text.split("\n")[1:]
    # 將每一行合併
    content = "\n".join(texts)
    print(content)
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# PTT八卦版爬蟲

# 基本參數

# PTT 八卦版
url = "https://www.ptt.cc/bbs/Gossiping/index.html"
payload = {"from": "/bbs/Gossiping/index.html", "yes": "yes"}

# 用session紀錄此次使用的cookie
rs = requests.session()
response = rs.post("https://www.ptt.cc/ask/over18", data=payload)

data = []  # 全部文章的資料
num = 0

# 爬取兩頁
for i in range(2):
    # get取得頁面的HTML
    # print(url)
    response = rs.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    # print(soup.prettify())  # 把排版後的 html 印出來

    # 找出每篇文章的連結
    titles = soup.find_all("div", class_="title")
    print("共 :", len(titles), "個, 分別是 :")
    for title in titles:
        # 如果文章已被刪除，連結為None
        if title.a != None:
            article_data = {}  # 單篇文章的資料
            page_url = "https://www.ptt.cc/" + title.a["href"]

            # 進入文章頁面
            response = rs.get(page_url)
            result = BeautifulSoup(response.text, "html.parser")
            # print(soup.prettify())  # 把排版後的 html 印出來

            # 找出作者、標題、時間、留言
            main_content = result.find("div", id="main-content")  # 唯一識別碼(id)
            article_info = main_content.find_all("span", class_="article-meta-value")

            if len(article_info) != 0:
                author = article_info[0].string  # 作者
                title = article_info[2].string  # 標題
                time = article_info[3].string  # 時間
            else:
                author = "無"  # 作者
                title = "無"  # 標題
                time = "無"  # 時間

            # print(author)
            # print(title)
            # print(time)
            print("---------------")  # 15個

            article_data["author"] = author
            article_data["title"] = title
            article_data["time"] = time

            # 將整段文字內容抓出來
            all_text = main_content.text
            # 以--切割，抓最後一個--前的所有內容
            pre_texts = all_text.split("--")[:-1]
            # 將前面的所有內容合併成一個
            one_text = "--".join(pre_texts)
            # 以\n切割，第一行標題不要
            texts = one_text.split("\n")[1:]
            # 將每一行合併
            content = "\n".join(texts)

            # print(content)
            article_data["content"] = content

            # 一種留言一個列表
            comment_dic = {}
            push_dic = []
            arrow_dic = []
            shu_dic = []

            # 抓出所有留言
            comments = main_content.find_all("div", class_="push")
            for comment in comments:
                # 分類標籤
                push_tag = comment.find("span", class_="push-tag").string
                # 使用者ID
                push_userid = comment.find("span", class_="push-userid").string
                # 留言內容
                push_content = comment.find("span", class_="push-content").string
                # 留言時間
                push_time = comment.find("span", class_="push-ipdatetime").string

                # print(push_tag, push_userid, push_content, push_time)

                dict1 = {
                    "push_userid": push_userid,
                    "push_content": push_content,
                    "push_time": push_time,
                }
                if push_tag == "推 ":
                    push_dic.append(dict1)
                if push_tag == "→ ":
                    arrow_dic.append(dict1)
                if push_tag == "噓 ":
                    shu_dic.append(dict1)

            # print(push_dic)
            # print(arrow_dic)
            # print(shu_dic)
            # print("---------------")  # 15個

            comment_dic["推"] = push_dic
            comment_dic["→"] = arrow_dic
            comment_dic["噓"] = shu_dic
            article_data["comment"] = comment_dic

            # print(article_data)
            data.append(article_data)
            num += 1
            print("第 " + str(num) + " 篇文章完成!")

    # 找到上頁的網址，並更新url
    url = "https://www.ptt.cc/" + soup.find("a", string="‹ 上頁")["href"]
    print("---------------")  # 15個

# print(data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# PTT 八卦版
url = "https://www.ptt.cc/bbs/Gossiping/index.html"

session = requests.Session()
payload = {"from": "/bbs/Gossiping/index.html", "yes": "yes"}
session.post(
    "https://www.ptt.cc/ask/over18?from=%2Fbbs%2FGossiping%2Findex.html", payload
)

# html_data = requests.get(url)  #直接抓, 抓不到資料, 因為有擋
html_data = session.get(url)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")

print("用select選全部標題<title>")
titles = soup.select(".title")  # 有點 尋找class="title"

for title in titles:
    print("內容 :", title.a.text)
    print("連結 :", title.a["href"])
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# PTT八卦版今日熱門文章

PTT_URL = "https://www.ptt.cc"


def get_web_page(url):
    html_data = requests.get(url=url, cookies={"over18": "1"})
    if html_data.status_code != 200:
        print("Invalid url:", html_data.url)
        return None
    else:
        return html_data.text


def get_articles(dom, date):
    soup = BeautifulSoup(dom, "html5lib")
    # Retrieve the link of previous page
    paging_div = soup.find("div", "btn-group btn-group-paging")
    print("共 :", len(paging_div), "個, 分別是 :")

    prev_url = paging_div.find_all("a")[1]["href"]

    articles = []
    divs = soup.find_all("div", "r-ent")
    print("共 :", len(divs), "個, 分別是 :")
    for d in divs:
        # If post date matched:
        if d.find("div", "date").text.strip() == date:
            # To retrieve the push count:
            push_count = 0
            push_str = d.find("div", "nrec").text
            if push_str:
                try:
                    push_count = int(push_str)
                except ValueError:
                    # If transform failed, it might be "爆", "X1", "X2", etc.
                    if push_str == "爆":
                        push_count = 99
                    elif push_str.startswith("X"):
                        push_count = -10

            # To retrieve title and href of the article:
            if d.find("a"):
                href = d.find("a")["href"]  # 輸出第一個 a tag 的 href 屬性內容
                title = d.find("a").text
                author = d.find("div", "author").text if d.find("div", "author") else ""
                articles.append(
                    {
                        "title": title,
                        "href": href,
                        "push_count": push_count,
                        "author": author,
                    }
                )

    return articles, prev_url


def get_author_ids(posts, pattern):
    ids = set()
    for post in posts:
        if pattern in post["author"]:
            ids.add(post["author"])
    return ids


current_page = get_web_page(PTT_URL + "/bbs/Gossiping/index.html")
if current_page:
    # To keep all of today's articles.
    articles = []
    # Today's date, here we remove the 0 at the head to match the format of PTT date.
    # API doc for strftime: https://docs.python.org/3/library/datetime.html#strftime-strptime-behavior
    # API doc for lstrip: https://www.tutorialspoint.com/python/string_lstrip.htm
    today = time.strftime("%m/%d").lstrip("0")
    current_articles, prev_url = get_articles(current_page, today)

    while current_articles:
        articles += current_articles
        current_page = get_web_page(PTT_URL + prev_url)
        current_articles, prev_url = get_articles(current_page, today)

    print("Today's 5566:")
    print(get_author_ids(articles, "5566"))

    print("\nThere are ", len(articles), " posts today.")
    threshold = 50
    print("Hot post(≥ %d push): " % threshold)
    for article in articles:
        if int(article["push_count"]) > threshold:
            print(article)

    # with as: https://openhome.cc/Gossip/Python/WithAs.html
    # json.dump: http://python3-cookbook.readthedocs.io/zh_CN/latest/c06/p02_read-write_json_data.html
    json_filename = "tmp_gossiping.json"
    with open(json_filename, "w", encoding="UTF-8") as fp:
        json.dump(articles, fp, indent=2, sort_keys=True, ensure_ascii=False)
    print("已存檔 :", json_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

PTT_URL = "https://www.ptt.cc"
FREEGEOIP_API = "http://freegeoip.net/json/"


def get_ip(dom):
    # e.g., ※ 發信站: 批踢踢實業坊(ptt.cc), 來自: 27.52.6.175
    pattern = "來自: \d+\.\d+\.\d+\.\d+"
    match = re.search(pattern, dom)
    if match:
        return match.group(0).replace("來自: ", "")
    else:
        return None


print("取得今日文章列表:")
current_page = get_web_page(PTT_URL + "/bbs/Gossiping/index.html")
if current_page:
    articles = []
    today = time.strftime("%m/%d").lstrip("0")
    current_articles, prev_url = get_articles(current_page, today)
    while current_articles:
        articles += current_articles
        current_page = get_web_page(PTT_URL + prev_url)
        current_articles, prev_url = get_articles(current_page, today)

    length = len(articles)
    print("共 :", length, "個, 分別是 :")
    print("共 %d 篇文章" % length)

    for i in range(0, 10):
        print(articles[i])

    print()
    print()
    print("取得前10篇文章的資料")
    for article in articles[:10]:
        print(article["title"])

    print("取得前10篇文章的IP:")
    country_to_count = dict()
    for article in articles[:10]:
        print("查詢 IP:", article["title"])
        print("111")
        page = get_web_page(PTT_URL + article["href"])
        print("222")
        if page:
            ip = get_ip(page)
            print(ip)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# 翔泳社, 取得RSS的標籤
url = "https://www.shoeisha.co.jp/rss/book/index.xml"
response = requests.get(url)  # 取得URL的資料
response.encoding = response.apparent_encoding  # 自動辨識字元編碼
print(response.text)  # HTML網頁內容

tag = "title"
soup = BeautifulSoup(response.text, "lxml")  # 剖析XML資料
for i, element in enumerate(soup.findAll(tag)):
    print("第", i, "筆 :", element.text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個

""" fail
# proxies 設置代理IP
from fake_useragent import UserAgent

ua = UserAgent()
def proxyGenerator():
   headers = {'user-agent': ua.random}
   res = requests.get('https://free-proxy-list.net/', headers=headers)
   soup = BeautifulSoup(res.text, 'lxml') 
   proxies_table = soup.find(id='proxylisttable')
   proxies = [] 
   for row in proxies_table.tbody.find_all('tr'):
     proxies.append({  
       'http': "http://" + row.find_all('td')[0].string + ":" +
               row.find_all('td')[1].string, 
       'https': "https://" + row.find_all('td')[0].string + ":" +
               row.find_all('td')[1].string        
     })   
   return random.choice(proxies)

while True:
   proxy = proxyGenerator()
   print("目前使用的代理伺服器: ", proxy)
   try:
      headers = {'user-agent': ua.random}
      url = "http://httpbin.org/ip"
      response = requests.get(url, headers=headers, proxies=proxy, verify=False)
      print("HTTP狀態碼 :", response.status_code)
      print(response.text)  # HTML網頁內容
      break
   except:
      print("連線錯誤! 搜尋其他的代理伺服器!")
      pass 
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "http://jigsaw.w3.org/HTTP/connection.html"
response = requests.get(url)
# 指定html.parser作為解析器
soup = BeautifulSoup(response.text, "html.parser")
# 把排版後的html印出來，因為未排版前有很多網頁語法缺乏換行符號，不易閱讀
# 必須借助於Beautiful Shop套件
print(soup.prettify())
# find_all()回傳的格式是串列list
# 而且contens的內容也是串列list
a_tags = soup.find_all("title")
for a_tag in a_tags:
    for b in a_tag.contents:
        print(str(b).strip())
a_tags = soup.find_all("h1")
for a_tag in a_tags:
    cc = ""
    for b in a_tag.contents:
        b = (
            str(b)
            .replace("<i>", "")
            .replace("</i>", "")
            .replace("\n", "")
            .replace("\r", "")
        )
        cc = cc + b
    print(cc.strip())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/f/stock/p/237123381"
response = requests.get(url)
# 指定html.parser作為解析器
soup = BeautifulSoup(response.text, "html.parser")
# 把排版後的html印出來，因為未排版前有很多網頁語法缺乏換行符號，不易閱讀
# 必須借助於Beautiful Shop套件
print(soup.prettify())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/f/stock/p/237123381"

headers = {
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "zh-TW,zh;q=0.9",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Upgrade-Insecure-Requests": "1",
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36",  # 使用者代理
}

# response = requests.get(url="https://example.com", headers=headers)
response = requests.get(url, headers=headers)
# 指定html.parser作為解析器
soup = BeautifulSoup(response.text, "html.parser")
# 把排版後的html印出來
# print(soup.prettify())
a_tags = soup.find_all("h1")

print("文章標題 :", a_tags[0].contents[0])

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/f/stock/p/237123381"
res = requests.get(url)
# 指定html.parser作為解析器
soup = BeautifulSoup(res.text, "html.parser")
# 把排版後的html印出來
# print(soup.prettify())
a_tags = soup.find_all("h1")

print("文章標題 :", a_tags[0].contents[0])

a_tags = soup.find_all("div", limit=1)
a_tag = a_tags[0]
cc = ""
for b in a_tag.contents:
    if str(b).find("gFINpq") >= 0:
        b = str(b).replace("\n", "").replace("\r", "")
        cc = cc + b
print(cc.strip())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/f/stock/p/237123381"
res = requests.get(url)
# 指定html.parser作為解析器
soup = BeautifulSoup(res.text, "html.parser")
# 把排版後的html印出來
# print(soup.prettify())
a_tags = soup.find_all("h1")

print("文章標題 :", a_tags[0].contents[0])

a_tags = soup.find_all("div", limit=1)
a_tag = a_tags[0]
cc = ""
for b in a_tag.contents:
    if str(b).find("gFINpq") >= 0:
        b = str(b)
        cc = cc + b
cc = cc.strip()

data = "原Po文章\n"

# 尋找前四筆，第一個是原Po文章，後三個則為熱門留言
for j in range(4):
    # 尋找最附近的<div class>有gFINpq
    datapos1 = cc.find("gFINpq")
    # 只保留這個字串以後的文字
    cc = cc[datapos1:]
    while True:
        # 尋找最附近的<span
        datapos1 = cc.find("<span")
        # 只保留<span以後的文字
        cc = cc[datapos1:]
        # 尋找最附近的>
        datapos1 = cc.find(">")
        # 尋找最附近的</span>
        datapos2 = cc.find("</span>")
        # 如果<span></span>中間出現了enUbOQ，表示這個步驟該結束了
        if cc[:datapos2].find("enUbOQ") >= 0:
            break
        # 如果<span></span>有資料，就合併在data字串裡
        if datapos1 + 1 < datapos2:
            # 但是<span></span>的資料，如果還有span就不行了
            if cc[datapos1 + 1 : datapos2].find("span") < 0:
                data = data + cc[datapos1 + 1 : datapos2] + "\n"
        # 只保留</span>之後的文字
        cc = cc[datapos2 + 7 :]
    # 後三個是熱門留言
    if j < 3:
        data = data + "\n*******熱門留言" + str(j + 1) + ":\n"
print(data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("example SP")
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


"""
# 基本

<html>：HTML 文件/根元素
<head>
HTML 中的 <head> 元素包含有關文件的機器可讀信息（後設資料），例如 標題、腳本、樣式表。

<body>：文件主體元素

<title>
HTML <title> 元素定義了顯示在瀏覽器標題欄或頁面標籤上的文件標題。它僅包含文本，元素內的標籤會被忽略。

<a>：超連結元素
<p>：段落元素
<img>: The Image Embed element
<b>: The Bring Attention To element
<meta>: The metadata element
<h1>–<h6>: The HTML Section Heading elements

<br>: The Line Break element

<script>: The Script element
<style>: The Style Information element

# 表格 list/table

<tr>: The Table Row element  # <tr>：table的row

<div>: The Content Division element

<ul>: The Unordered List element
<li>: The List Item element
<link>: The External Resource Link element
<section>: The Generic Section element
<strong>: The Strong Importance element
<center>: The Centered Text element
<ol>: The Ordered List element
<span>: The Content Span element
<td>: The Table Data Cell element
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# lineimage.py

url = "https://store.line.me/stickershop/product/8991459/zh-Hant"
url = "https://store.line.me/stickershop/product/10571593/zh-Hant"
html = requests.get(url)
soup = BeautifulSoup(html.text, "html.parser")

# 下載貼圖
datas = soup.find_all("li", {"class": "mdCMN09Li FnStickerPreviewItem"})
print("共 :", len(datas), "個, 分別是 :")

for data in datas:
    # 將字串資料轉換為字典
    # json 轉 字典
    imginfo = json.loads(data.get("data-preview"))
    id = imginfo["id"]
    html_data = requests.get(imginfo["staticUrl"])  # 載入圖片

    full_path = os.path.join(download_foldername, id)  # 儲存的路徑和主檔名

    # 儲存圖片
    img_filename = full_path + ".png"
    with open(img_filename, "wb") as fp:
        fp.write(html_data.content)
    print("已存檔 :", img_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# lineimage_adv.py

url = "https://store.line.me/stickershop/product/8991459/zh-Hant"
url = "https://store.line.me/stickershop/product/10571593/zh-Hant"
html = requests.get(url)
soup = BeautifulSoup(html.text, "html.parser")

# 下載貼圖
print("找全部的超連結<a> +  條件")
datas = soup.find_all("a", {"class": "FnRelatedStickerLink"})
for data in datas:
    imginfo = data.find("img")
    id = re.findall(r"[\d]+", data["href"])[0]
    html_data = requests.get(imginfo["src"])  # 載入圖片

    full_path = os.path.join(download_foldername, id)  # 儲存的路徑和主檔名
    img_filename = full_path + ".png"
    # 儲存圖片
    with open(img_filename, "wb") as fp:
        fp.write(html_data.content)
    print("已存檔 :", img_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://store.line.me/stickershop/product/8991459/zh-Hant"

html = requests.get(url)

soup = BeautifulSoup(html.text, "html.parser")
datas = soup.find_all("li", {"class": "mdCMN09Li FnStickerPreviewItem"})
print("共 :", len(datas), "個, 分別是 :")

for data in datas:
    # json 轉 字典
    imginfo = json.loads(data.get("data-preview"))
    id = imginfo["id"]
    html_data = requests.get(imginfo["staticUrl"])

    img_filename = download_foldername + id + ".png"
    with open(img_filename, "wb") as fp:
        fp.write(html_data.content)
    print("已存檔 :", img_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# load_url_images.py
from urllib.request import urlopen

# 第3屆埔里跑 Puli Power 山城派對馬拉松  向善橋(約34K)
url = "http://tw.running.biji.co/index.php?q=album&act=photo_list&album_id=30668&cid=5791&type=album&subtitle=第3屆埔里跑 Puli Power 山城派對馬拉松-向善橋(約34K)"
html = requests.get(url)

soup = BeautifulSoup(html.text, "html.parser")

title = soup.find("h1", {"class": "album-title flex-1"}).text.strip()

url = "https://running.biji.co/index.php?pop=ajax&func=album&fename=load_more_photos_in_listing_computer"

payload = {
    "type": "album",
    "rows": "0",
    "need_rows": "20",
    "cid": "5791",
    "album_id": "30668",
}
html = requests.post(url, data=payload)

# 在回應頁面中找出所有照片連結
soup = BeautifulSoup(html.text, "html.parser")

# 處理所有 <img> 標籤
photos = soup.select(".photo_img")  # 有點 尋找class="photo_img"

for photo in photos:
    # 讀取 src 屬性內容
    src = photo["src"]
    # 讀取 .jpg 檔
    if src != None and (".jpg" in src):
        # 設定圖檔完整路徑
        full_path = src
        filename = full_path.split("/")[-1]  # 取得圖檔名
        # same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名
        print(full_path)
        # 儲存圖片
        try:
            image = urlopen(full_path)
            img_filename = os.path.join(download_foldername, filename)
            print("本地檔案 :", img_filename)
            with open(img_filename, "wb") as fp:
                fp.write(image.read())
            print("已存檔 :", img_filename)
        except:
            print("{} 無法讀取!".format(filename))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# load_url_images_adv.py
from urllib.request import urlopen

# 第3屆埔里跑 Puli Power 山城派對馬拉松  向善橋(約34K)
url = "http://tw.running.biji.co/index.php?q=album&act=photo_list&album_id=30668&cid=5791&type=album&subtitle=第3屆埔里跑 Puli Power 山城派對馬拉松-向善橋(約34K)"
html = requests.get(url)

soup = BeautifulSoup(html.text, "html.parser")

title = soup.find("h1", {"class": "album-title flex-1"}).text.strip() + "_全部相片"

url = "https://running.biji.co/index.php?pop=ajax&func=album&fename=load_more_photos_in_listing_computer"

# 在回應頁面中找出所有照片連結
soup = BeautifulSoup(html.text, "html.parser")

for i in range(200):
    payload = {
        "type": "album",
        "rows": str(i * 20),
        "need_rows": "20",
        "cid": "5791",
        "album_id": "30668",
    }
    html = requests.post(url, data=payload)
    soup = BeautifulSoup(html.text, "html.parser")
    # 處理所有 <img> 標籤
    photos = soup.select(".photo_img")  # 有點 尋找class="photo_img"
    for photo in photos:
        # 讀取 src 屬性內容
        src = photo["src"]
        # 讀取 .jpg 檔
        if src != None and (".jpg" in src):
            # 設定圖檔完整路徑
            full_path = src
            filename = full_path.split("/")[-1]  # 取得圖檔名
            # same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名
            print(full_path)
            # 儲存圖片
            try:
                image = urlopen(full_path)
                img_filename = os.path.join(download_foldername, filename)
                print("本地檔案 :", img_filename)
                with open(img_filename, "wb") as fp:
                    fp.write(image.read())
                print("已存檔 :", img_filename)
            except:
                print("{} 無法讀取!".format(filename))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

df = []
baseurl = (
    "https://www.1111.com.tw/job-bank/job-index.asp?si=1&ks=電腦&ss=s&ps=100&page="  # 電腦
)

# 取得總頁數
html = requests.get(baseurl + "1")
soup = BeautifulSoup(html.text, "lxml")
tem = soup.find("span", class_="Nexup").text
page = int(tem.replace("1 / ", ""))
if page > 15:  # 最多取15頁資料
    page = 15
# 逐頁讀取資料
for i in range(page):
    url = baseurl + str(i + 1)
    html = requests.get(url)
    soup = BeautifulSoup(html.text, "lxml")
    job = soup.select(".jbInfoin")  # 有點 尋找class="jbInfoin"
    for j in range(len(job)):
        work = job[j].h3.a.text  # 職務名稱
        work = work.replace("【誠徵】", "").replace("【急徵】", "").replace("誠徵", "")
        site = "https:" + job[j].h3.a.get("href")  # 工作網址
        company = job[j].h4.a.text  # 公司名稱
        companysort = job[j].find("div", class_="csort").a.text  # 公司類別
        area = job[j].find("span", class_="location").a.text  # 工作地點
        tem = job[j].find("div", class_="needs").text
        temlist = tem.split("|")
        salary = temlist[0]  # 薪資
        experiment = temlist[1]  # 工作經驗
        school = temlist[2]  # 學歷
        tem = job[j].find("div", class_="jbInfoTxt")
        temlist = tem.find_all("p")
        content = ""  # 工作內容
        for k in range(len(temlist)):
            content = content + temlist[k].text

        dfmono = pd.DataFrame(
            [
                {
                    "職務名稱": work,
                    "工作網址": site,
                    "公司名稱": company,
                    "公司類別": companysort,
                    "工作地點": area,
                    "薪資": salary,
                    "工作經驗": experiment,
                    "學歷": school,
                    "工作內容": content,
                }
            ],
        )
        df.append(dfmono)
    print("處理第 " + str(i + 1) + " 頁完畢！")
df = pd.concat(df, ignore_index=True)
df.to_excel("tmp_1111data1.xlsx", index=0)  # 存為excel檔

print("------------------------------------------------------------")  # 60個

# compare2.py

# 1111data.py

df = []
baseurl = (
    "https://www.1111.com.tw/job-bank/job-index.asp?si=1&ks=電腦&ss=s&ps=100&page="  # 電腦
)

# 取得總頁數
html = requests.get(baseurl + "1")
soup = BeautifulSoup(html.text, "lxml")
tem = soup.find("select", class_="custom-select").text
page = int(tem.replace("1 / ", ""))
if page > 15:  # 最多取15頁資料
    page = 15
# 逐頁讀取資料
for i in range(page):
    url = baseurl + str(i + 1)
    html = requests.get(url)
    soup = BeautifulSoup(html.text, "lxml")
    job = soup.select(".it-md")  # 有點 尋找class="it-md"
    for j in range(len(job)):
        work = job[j].find("div", class_="position0").a.text  # 職務名稱
        work = work.replace("【誠徵】", "").replace("【急徵】", "").replace("誠徵", "")
        site = "https://www.1111.com.tw" + job[j].find("div", class_="position0").a.get(
            "href"
        )  # 工作網址
        company = job[j].find("div", class_="d-none d-md-flex jb-organ").a.text  # 公司名稱
        companysort = (
            job[j].find("span", class_="d-none d-md-block").text.replace("｜", "")
        )  # 公司類別
        tem = job[j].find("div", class_="text-truncate needs").select("span")
        area = tem[0].text  # 工作地點
        salary = tem[1].text  # 薪資
        experiment = tem[2].text  # 工作經驗
        school = tem[3].text  # 學歷
        tem = job[j].find("div", class_="col-12 jbInfoTxt UnExtension").select("p")
        content = ""  # 工作內容
        for k in range(len(tem)):
            content = content + tem[k].text

        dfmono = pd.DataFrame(
            [
                {
                    "職務名稱": work,
                    "工作網址": site,
                    "公司名稱": company,
                    "公司類別": companysort,
                    "工作地點": area,
                    "薪資": salary,
                    "工作經驗": experiment,
                    "學歷": school,
                    "工作內容": content,
                }
            ],
        )
        df.append(dfmono)
    print("處理第 " + str(i + 1) + " 頁完畢！")
df = pd.concat(df, ignore_index=True)
df.to_excel("tmp_1111data2.xlsx", index=0)  # 存為excel檔

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" wait long
print("requests 1")

# 讀取遠端檔案
html_data = requests.get("https://tw.yahoo.com/")
print("網頁程式碼：%s" % (html_data.text))  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

base_url = "https://zipcloud.ibsnet.co.jp/api/search"

query_parameter = "?zipcode="

zipcode = "1600021"

request_url = base_url + query_parameter + zipcode

request_url

requests.get(request_url).json()  # html_data轉成json格式

# 有這樣的 API 啊，網址是：https://zipcloud.ibsnet.co.jp/doc/api，請幫我寫出來

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 郵遞區號
zipcode = "1000001"

# API 端點
api_endpoint = f"https://zipcloud.ibsnet.co.jp/api/search?zipcode={zipcode}"

# 進行查詢
html_data = requests.get(api_endpoint)

# 檢查回應狀態
if html_data.status_code == 200:
    # 解析回應內容
    data = html_data.json()  # html_data轉成json格式

    # 驗證 API 回應狀態
    if data["status"] == 200:
        # 取出第一筆地址資訊
        address_info = data["results"][0]

        # 印出完整郵遞區域
        print(f"{address_info['address1']} {address_info['address2']} {address_info['address3']}")
    else:
        print("API 回應錯誤，訊息：", data["message"])
else:
    print("API 查詢失敗，狀態碼：", html_data.status_code)
    print("HTTP狀態碼 :", html_data.status_code)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" fail
# 郵遞區號
zipcode = "100-0001"

# API 端點
api_endpoint = "http://your_api_endpoint"

# 你的 API 金鑰
api_key = "your_api_key"

# 設定查詢參數
params = {
    "apikey": api_key,
    "zipcode": zipcode,
}

# 進行查詢
html_data = requests.get(api_endpoint, params=params)

# 檢查回應狀態
if html_data.status_code == 200:
    # 解析回應內容
    data = html_data.json()  # html_data轉成json格式

    # 印出郵遞區域
    print(data["area"])
else:
    print("API 查詢失敗，狀態碼：", html_data.status_code)
    print("HTTP狀態碼 :", html_data.status_code)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

api_url = "https://collectionapi.metmuseum.org/public/collection/v1/objects"
html_data = requests.get(api_url)

response_dict = html_data.json()  # html_data轉成json格式

response_dict.keys()
response_dict["total"]

get_object_url = (
    "https://collectionapi.metmuseum.org/public/collection/v1/objects/435864"
)

html_data = requests.get(get_object_url)
html_data.json()["objectURL"]  # html_data轉成json格式
html_data.json()["title"]  # html_data轉成json格式
html_data.json()["primaryImageSmall"]  # html_data轉成json格式

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 抓圖部分

photos = list()
print(photos)
for link in photos:
    item = urllib.parse.urlparse(link)
    q = urllib.parse.parse_qs(item.query)
    target = urllib.parse.urlparse(q["u"][0])
    # os.path.basename(url)  # 取出路徑中的檔案名稱
    filename = os.path.basename(target.path)
    urllib.request.urlretrieve(link, os.path.join("images", filename))
    print("Storing " + filename)
    time.sleep(3)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# useful
def get_text(tag):
    if tag:
        return tag.text.strip()
    else:
        return "N/A"


url = "https://movies.yahoo.com.tw/movie_intheaters.html"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    "AppleWebKit/537.36 (KHTML, like Gecko)"
    "Chrome/63.0.3239.132 Safari/537.36"
}

url = "https://movies.yahoo.com.tw/movie_intheaters.html/?page={0}"
for page in range(1, 11):
    url = url.format(page)
    print("抓取: 第" + str(page) + "頁 網路資料中...")

url = "https://movies.yahoo.com.tw/movie_intheaters.html/?page=1"

# 固定換法
html_data = requests.get(url)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")  # 傳回soup物件可解析網頁
# 換成
soup = get_soup_from_url(url)

"""
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.132 Safari/537.36"
}
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 58")
url = "https://tw.stock.yahoo.com/quote/2330"  # 台積電 Yahoo 股市網址
html_data = requests.get(url)  # 取得網頁內容

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")  # 轉換內容

print("找下一個標題<h1>")
title = soup.find("h1")  # 找到 h1 的內容

a = soup.select(".Fz(32px)")[0]  # 找到第一個 有點 尋找class="Fz(32px)"
b = soup.select(".Fz(20px)")[0]  # 找到第一個 有點 尋找class="Fz(20px)"

s = ""  # 漲或跌的狀態
try:
    # 如果 main-0-QuoteHeader-Proxy id 的 div 裡有 C($c-trend-down) 的 class
    # 表示狀態為下跌
    if soup.select("#main-0-QuoteHeader-Proxy")[0].select(".C($c-trend-down)")[0]:
        s = "-"
except:
    try:
        # 如果 main-0-QuoteHeader-Proxy id 的 div 裡有 C($c-trend-up) 的 class
        # 表示狀態為上漲
        if soup.select("#main-0-QuoteHeader-Proxy")[0].select(".C($c-trend-up)")[0]:
            s = "+"
    except:
        # 如果都沒有包含，表示平盤
        s = "-"

print(f"{title.get_text()} : {a.get_text()} ( {s}{b.get_text()} )")  # 印出結果

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 59")

from concurrent.futures import ThreadPoolExecutor

# 建立要抓取的股票網址清單
stock_urls = [
    "https://tw.stock.yahoo.com/quote/2330",
    "https://tw.stock.yahoo.com/quote/0050",
    "https://tw.stock.yahoo.com/quote/2317",
    "https://tw.stock.yahoo.com/quote/6547",
]


# 將剛剛的抓取程式變成「函式」
def getStock(url):
    html_data = requests.get(url)
    soup = BeautifulSoup(html_data.text, "html.parser")
    print("找下一個標題<h1>")
    title = soup.find("h1")
    a = soup.select(".Fz(32px)")[0]  # 有點 尋找class="Fz(32px)"
    b = soup.select(".Fz(20px)")[0]  # 有點 尋找class="Fz(20px)"

    s = ""
    try:
        if soup.select("#main-0-QuoteHeader-Proxy")[0].select(".C($c-trend-down)")[0]:
            s = "-"
    except:
        try:
            if soup.select("#main-0-QuoteHeader-Proxy")[0].select(".C($c-trend-up)")[0]:
                s = "+"
        except:
            state = ""
    print(f"{title.get_text()} : {a.get_text()} ( {s}{b.get_text()} )")


executor = ThreadPoolExecutor()  # 建立非同步的多執行緒的啟動器
with ThreadPoolExecutor() as executor:
    executor.map(getStock, stock_urls)  # 開始同時爬取股價

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 44 讀取網頁中的表格")

url = "https://tw.stock.yahoo.com/s/list.php?\
c=%A8%E4%A5%A6%B9q%A4l&rr=0.84235400%201556957344"

# 取得網頁原始程式碼
res = requests.get(url).text

# 以html.parser解析程式解析程式碼
soup = BeautifulSoup(res, "html.parser")

print("找全部的xx<tr> + 條件")  # 以<tr>並配合屬性取得表格中每列內容
rows = soup.find_all("tr", {"height": "30"})  # <tr>：table的row

# 印出要查詢資料各欄位名稱
print("代號 名稱  時間  成交  買進   賣出  漲跌   張數   昨收   開盤  最高  最低")
# 讀取每列的內容，找出<td>
for row in rows:
    if row.find("td"):
        # 屬性stripped_strings去餘每欄中字串的空白符號
        cols = [item for item in row.stripped_strings]
        # 讀取List物件的元素
        for item in range(0, len(cols)):
            print(cols[item], end="\t")
        print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個

# foreign.py

url = "https://tw.stock.yahoo.com/d/i/fgbuy_tse.html"

res = requests.get(url).text
print(res)

soup = BeautifulSoup(res, "html.parser")

# 以<tr>並配合屬性取得表格中每列內容
rows = soup.find_all("tr", {"bgcolor": "#FFFFFF"})  # <tr>：table的row

# 印出要查詢資料各欄位名稱
print("名 次 股票代號/名稱  成交價  漲　跌  買超張數  外資持股張數  外資持股比率")

# 讀取每列的內容，找出<td>
for row in rows:
    if row.find("td"):
        # 屬性stripped_strings去餘每欄中字串的空白符號
        cols = [item for item in row.stripped_strings]
        # 讀取List物件的元素
        for item in range(0, len(cols)):
            print(cols[item], end="\t")
        print()  # 換行

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup(html_data.text.encode("utf-8"), "html.parser")

from concurrent.futures import ThreadPoolExecutor


def thread1(my_list):  # 編輯下載函式
    print(my_list)  # 印出網址
    for _ in ragne(5):
        print("1")
        time.sleep(0.5)
    print("a")


my_list = [1, 2, 3, 4, 5]
executor = ThreadPoolExecutor()  # 建立非同步的多執行緒的啟動器
with ThreadPoolExecutor() as executor:
    executor.map(thread1, my_list)  # 同時下載圖片

# url = "https://data.kcg.gov.tw/dataset/6f29f6f4-2549-4473-aa90-bf60d10895dc/resource/30dfc2cf-17b5-4a40-8bb7-c511ea166bd3/download/lightrailtraffic.json"

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

soup = BeautifulSoup(string_html_data, "html.parser")
soup = BeautifulSoup(string_html_data, "lxml")

print(dir(soup))  # bs4 可以用的函數

# 有卡條件
print("BeautifulSoup 測試 53")

url = "https://www.ptt.cc/bbs/Beauty/M.1638380033.A.7C7.html"

# 不使用  cookies 也可以抓網頁
html_data = requests.get(url=url, cookies=cookies)
# html_data = requests.get(url=url)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")


"""
select 是選全部
find 是找第一個
find_all 是找全部
"""

string_html_data = "<p><!-- 註解文字 --></p>"


# img_filename = os.path.join(download_foldername, img_filename)
# print("本地檔案 :", img_filename)

# 用find找
cc = soup.findAll("item")

# ???
download_foldername = url.split("/")[-1]
# same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名

# 保留給 讀取錯誤碼
from urllib.error import HTTPError


def getTitle(url):
    try:
        html = urlopen(url)
    except HTTPError as e:
        print(e)
        return None
    try:
        soup = BeautifulSoup(html, "html.parser")
    except AttributeError as e:
        return None
    return title


"""

<h1> ~ <h6>標題 (Heading)
<b>粗體 (Bold)
<b>：粗體文字
<i>：斜體文字

<div>分區 (Division)

<table>表格 (Table)
<tr>表格列 (Table Row)	放在 <table> 裡面，代表表格中的「橫向一列」，內部需搭配 <th>（表頭儲存格）或 <td>（一般儲存格）。

文字或連結
    <p>：定義段落
    <a>：定義超連結
    <span>：定義行內元素，常用於設置特殊樣式或JS操作
    <img>：定義圖片

列表

    <ul>：無序列表
    <ol>：有序列表
    <li>：列表項

表格
    <table>：定義表格
    <tr>：定義表格的行
    <th>：定義表格的標題行
    <td>：定義表格的資料行


"""

# download_foldername = url.split("/")[-1] # 用網址名當下載資料夾
# same ? filename = os.path.basename(full_path)  # 從圖片網址取出檔案名


# html = requests.get(url).text NG, 要用 headers
html = requests.get(url, headers=headers).text
print(html)

soup = BeautifulSoup(html, "html.parser")  # 解析原始碼

print("找下一個標題<h1> + 條件")
title = soup.find("h1", class_="article-title")

# <article class="w-full mb-5 last:mb-0"><a class="flex relp></div></a></article>
article = soup.find("article", class_="container-fluid article")

datas = soup.find("div", class_="contents_box02")
print("共 :", len(datas), "個, 分別是 :")

title = datas.find("span", "font_black15").text
nums = datas.find_all("div", class_="ball_tx ball_green")

num = datas.find("div", class_="ball_red").text


""" 保留
<img src="https://www.cns11643.gov.tw/img/bgH.jpg" width="320" alt="全字庫"><br>
<img src="data/google.jpg" width="400" alt="Google"><br>
"""

# savie pic

# pppppppppppp

# .split("/")[-1]

# fp = open(img_filename, "wb")  # 使用 open 設定以二進位格式寫入圖片檔案
# soup = BeautifulSoup(string_html_data, "lxml")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# html使用<a>標籤來製作連結
# 抓取網頁所有的 <a href="XXXXXXXXXXXXX">YYYYYYYYYY</a> 之XXXXXXXXXXXXX部分 即網頁連結


print("------------------------------")  # 30個

#  下載雅虎/譯典通 的英文字念法

word = "elephant"

# 直接組合美式發音網址（資料夾 m 代表美式，f 代表英式）
mp3_url = f"https://s.yimg.com/bg/dict/dreye/live/m/{word.lower()}.mp3"

headers = {"User-Agent": "Mozilla/5.0"}
html_data = requests.get(mp3_url, headers=headers)

if html_data.status_code == 200:
    mp3_filename = f"{word}_us.mp3"
    with open(mp3_filename, "wb") as fp:
        fp.write(html_data.content)
    # tmp print(f"直接下載成功：{word}_us.mp3")
    print("已存檔 :", mp3_filename)
else:
    print(f"找不到固定路徑音檔（狀態碼：{html_data.status_code}），建議改用方法一。")
    print("HTTP狀態碼 :", html_data.status_code)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

word = "elephant"  # 欲查詢的單字

url = f"https://tw.dictionary.search.yahoo.com/search?p={word}"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

html_data = requests.get(url, headers=headers)

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "html.parser")
print(soup.prettify())  # 把排版後的 html 印出來

# 1. 找到包含「美式」的區塊，並取得按鈕的 class
us_audio_id = None
for block in soup.select("div.compText"):
    print("a")
    if "美式" in block.get_text():
        print("b")
        sound_span = block.select_one("span.dict-sound")
        if sound_span:
            print("c")
            # 從 class 列表中找出 "audio-xxxx"
            for cls in sound_span.get("class", []):
                if cls.startswith("audio-"):
                    us_audio_id = cls
                    break
    if us_audio_id:
        print("x")
        break

# 2. 在網頁原始碼的 JS 資料中，用正則表達式找出該 ID 對應的 MP3 網址
if us_audio_id:
    print("a1")
    # Yahoo 字典通常會把音檔路徑存成 JSON 格式，包含該 audio_id 與 .mp3 網址
    pattern = rf'"{us_audio_id}"\s*:\s*\{{[^}}]*?"url"\s*:\s*"([^"]+\.mp3)"'
    match = re.search(pattern, html_data.text)
    print("a2", match)

    if match:
        # 處理 JSON 跳脫字元（例如 \/ 轉為 /）
        mp3_url = match.group(1).replace("\\/", "/")
        print(f"找到美式發音網址: {mp3_url}")

        # 3. 下載 MP3 檔案
        audio_data = requests.get(mp3_url, headers=headers).content
        with open(f"{word}_us.mp3", "wb") as fp:
            fp.write(audio_data)
        print(f"已儲存為 {word}_us.mp3")
    else:
        print("有找到 ID，但無法從原始碼匹配到 MP3 網址（網頁結構可能已更新）。")
else:
    print("找不到美式發音按鈕。")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

animals = []

animals.append("鼠")
animals.append("牛")
animals.append("虎")
animals.append("兔")
animals.append("龍")
print(animals)

all_animals = "".join(animals)  # 將段落內容串在一起, 使用連接字串
print(all_animals)

all_animals = "|_|".join(animals)  # 將段落內容串在一起, 使用連接字串
print(all_animals)


exist_url = []
link_list = []
unique_list = list(set(link_list) - set(exist_url))


# 取得屬性值
# 對於有屬性值的節點，就用get("屬性")或類似字典的方式["屬性"]取得屬性值。
# 取得<img>標籤中的src屬性值：

print("------------------------------------------------------------")  # 60個

"""
print("本地檔案 :", img_filename)
with open(img_filename, "wb") as fp:
    img_data = urllib.request.urlopen(img_url).read()
    fp.write(img_data)

"""

# enumerate的用法

animals = []

animals.append("鼠")
animals.append("牛")
animals.append("虎")
animals.append("兔")
animals.append("龍")
print(animals)


for i, animal in enumerate(animals):
    print("第{}名：{}".format(i + 1, animal))


for i, book in enumerate(books):
    print("第{}名：".format(i - 22), end="\t")
    print(book.find("img")["alt"])
    for info in book.find("ul").find_all("li"):  # 取得 全部 <li></li>
        print(info.text)


print("找全部的影像<img> + 條件")
imglist = soup.find_all("img", {"class": "cover"})

books = soup.find_all("li", {"class": "item"})

print("多重取得")
imglist = soup.find_all(["a", "img"])  # 多重取得, 找全部的 超連結<a> 或 影像<img>

for img in imglist:
    print("全部 :", img)
    img_url = img["src"]  # = img.get("src")
    print("網址 :", img_url)

    # 讀取 src 和　href 屬性內容
    src = img.get("src")
    href = img.get("href")
    filename = os.path.basename(full_path)  # 從圖片網址取出檔案名
    print(full_path)
    # 儲存圖片
    try:
        image = urlopen(full_path)
        img_filename = os.path.join(download_foldername, filename)
        print("本地檔案 :", img_filename)
        fp = open(img_filename, "wb")
        fp.write(image.read())
        fp.close()
        print("已存檔 :", img_filename)
    except:
        print("{} 無法讀取!".format(filename))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename = "tmp_cna_news.txt"

with open(filename, "w", encoding="utf-8") as fp:
    fp.write("AAAAAAA\n")
    fp.write("BBBBBBB\n")
    print("已存檔 :", filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("一些 BeautifulSoup 的屬性或方法")

# Beautiful Soup 幫我們將 html 檔案轉換為 bs4 的物件，像是標籤（Tag），

"""
# 感覺上像是
select_one = find
select     = find_all

"""

# html_data = requests.get(url) 的屬性

print("網址：%s" % (html_data.url))
print("狀態：%s" % (html_data.status_code))
print("表頭：%s" % (html_data.headers))
# many print("網頁程式碼：%s" % (html_data.text))

"""
Response屬性
content 取得二進位資料 例如可以取得網路圖檔
encoding 取得或設定網頁的編碼模式
headers 取得網頁的表頭資訊
text 取得網頁的所有程式碼
status_code 取得網頁的連線狀態
    200: 請求成功
    400 伺服器無法理解請求
    404伺服器找不到請求資源, 可能是連接的url錯誤
url 取得網頁的網址
"""

# CDA-A6
# raspberry

""" NG
#從CSV引入數據
df = pd.read_csv("https://opendata.epa.gov.tw/ws/Data/ATM00625/?$format=csv")
print(df)

#選出高雄市的數據

df1 = df.set_index(['county'])
df1.loc['高雄市']
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 使用代理抓資料
# 原本是 html = urlopen(htmlname) NG
# 改用
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.142 Safari/537.36"
}
request = urllib.request.Request(htmlname, headers=headers)
html = ""
response = urllib.request.urlopen(request)
html = response.read().decode("utf-8")

# 以BeautifulSoup的"lxml"模式解析網頁，設定為soup物件
# soup = BeautifulSoup(html, "lxml")


def get_resource(url):
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        "AppleWebKit/537.36 (KHTML, like Gecko)"
        "Chrome/63.0.3239.132 Safari/537.36"
    }
    return requests.get(url, headers=headers)


file = "tmp_words.csv"
with open(file, "w+", newline="", encoding="utf-8") as fp:
    writer = csv.writer(fp)
    for word in eng_words:
        writer.writerow(word)

siteurl = rooturl + itemurl  # 組成完整網址

items = soup.select(
    ".grid-restaurants__item__inner"
)  # 有點 尋找class="grid-restaurants__item__inner"
itemurl = item.select(".resto-inner-title a")[0]["href"]  # 網址
soup.find("input", {"class": "form-control"})["data-max_page"]

# 分類
kind = soup.select(".content-header-desc__detail")[1].text.strip()

# 區
area = soup.select(".content-header-desc__detail")[2].text.strip()

item_desc = soup.select(".location-item .location-item__desc")  # 店名、地址

name = item_desc[0].select("p")[0].text  # 店名

# 圖片名稱
img_url = (
    soup.find("div", {"class": "images-featured-big-slider"}).get("style").split("'")[1]
)
lat = soup.select("#js-location-map")[0]["data-lat"]  # 緯度
lng = soup.select("#js-location-map")[0]["data-lon"]  # 經度

# 電話
tel = soup.select(".location-item .location-item__desc")[2].text.strip()

# 地址
addr = item_desc[0].select("p")[1].text.replace(" ", "").replace("\n", "").strip()

desc = soup.select(".restaurant-desc")[0].text.strip()

# 營業時間
working_hours = soup.select(".location-item .location-item__desc")[1].text.strip()
print("分類:", kind)  # 分類
print("地區:", area)  # 地區
print("店名:", name)  # 店名
print("網址:", siteurl)  # 網址
print("圖片名稱:", img_url)  # 圖片名稱
print("緯度:", lat)  # 緯度
print("經度:", lng)  # 經度
print("電話:", tel)  # 電話
print("地址:", addr)  # 地址
print("說明:", desc)  # 說明
print("營業時間:", working_hours + "\n")  # 營業時間

# 找出 下一頁按鈕指向的網址
path = soup.find("a", {"class": "page-arrow"})  # 「>」 下一頁按鈕
fullurl = path["href"]  # 讀取 href 內容


url = "https://www.ptt.cc/bbs/C_Chat/index.html"

# domain 由網址找出 根網址
domain = "{}://{}".format(
    urllib.parse.urlparse(url).scheme, urllib.parse.urlparse(url).hostname
)
print("domain :", domain)


# 發現全部的文章標題都在class="title"的div中
print("找全部的內容分區元素<div> + 條件")
titles = soup.find_all("div", class_="title")  # 文章標題
for title in titles:
    print("標題 :", title.text.strip())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from urllib.parse import urljoin

url = "http://www.majortests.com/word-lists/word-list-01.html"
PTT = "https://wwww.ptt.cc/bbs/movie/index.html"

catalog = ["movie", "NBA", "Gossiping"]

for i in range(1, 5):
    print(url)
    url = urljoin(url, "world-list-0{0}.html".format(i))
    print(url)
    print("---------------")  # 15個

print("---------------")  # 15個

for item in catalog:
    print(PTT)
    url = urljoin(PTT, "../{0}/index.html".format(item))
    print(url)
    print("---------------")  # 15個

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# soup = BeautifulSoup(html_data.text, "html5lib")  # 使用 html5lib 解析器

# class_ 的"_"符號是因為class是保留字，所以加上_符號作區別

# 靜態爬蟲 套件 bs4 (BeautifulSoup4)
# 需要對HTTP 做出請求的庫，叫做request


folder_path = f"./tmp_download_folder/{input_image}/"  # 資料夾路徑
img_name = folder_path + f"{n}.jpg"  # 檔案名稱命名規則制定

r = requests.get(a)
os.makedirs(folder_path, exist_ok=True)  # 創建 folder_path 這個變數當中的資料路徑的資料夾，並且卻仁存在
with open(img_name, "wb") as f:  # 打開檔案名(img_name)，透過二進制寫入(wb)，
    f.write(r.content)  # 寫入r讀到的所有資料(request.get(a))


# 輸出JSON檔案
jsonfilename = "tmp_json.json"
with open(jsonfilename, "w") as fp:
    json.dump(data, fp)

with open(jsonfilename, "w", encoding="utf-8") as fp:
    json.dump(data, fp)


csv_filename = "tmp_songs-utf-8-sig.csv"
with open(csv_filename, "w", newline="", encoding="UTF-8-sig") as csvfile:
    write = csv.writer(csvfile)
    write.writerow(["排名", "歌名", "連結", "作者", "發行日期"])
    # 透過ajas爬蟲得到的結果寫入
    write.writerow([song_rank, song_name, song_url, song_artist, song_date])


# same
lyric = soup.find("div", class_="lyrics").text
lyric = soup.find("div", {"class": "lyrics"}).text


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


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

import sys
import requests
import re
from bs4 import BeautifulSoup


def get_html_data1(url):
    print("取得網頁資料: ", url)
    resp = requests.get(url)
    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if resp.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url: ", resp.url)
        return None
    else:
        return resp


print("BeautifulSoup 測試 1")

url = "https://pornav.co/"
html_data = get_html_data1(url)
if html_data:
    soup = BeautifulSoup(html_data.text, "html.parser")
    # print(soup.prettify())  #prettify()這個函數可以將DOM tree以比較美觀的方式印出。

    print("取得網頁標題", soup.title)

    print("搜尋網頁中的 jpg圖片連結")
    regex = re.compile(".*\.jpg")
    imglist = soup.find_all("img", {"src": regex})
    for img in imglist:
        print(img["src"])

else:
    print("無法取得網頁資料")


print("BeautifulSoup 測試 作業完成")

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

# post 與 payload的寫法 目前不能用
import requests

url = "http://www.ibon.com.tw/retail_inquiry_ajax.aspx"
payload = {"strTargetField": "COUNTY", "strKeyWords": "南投縣"}
html = requests.post(url, data=payload)
html.encoding = "utf-8"

url = "http://www.ibon.com.tw/retail_inquiry.aspx#gsc.tab=0"
r = requests.get(url)
r.encoding = "utf-8"
html = BeautifulSoup(r.text, "html.parser")

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個

html_data.encoding = "UTF-8"  # 設定讀取編碼(預設 UTF-8)
soup = BeautifulSoup(html_data.text, "html.parser")

print("取得網頁標題", soup.title)
print("取得網頁標題", soup.title.text)

# ------------------------------------------------------------  # 60個
# ------------------------------------------------------------  # 60個


img = soup.find("img")

# 取出Logo圖片的正規運算式
match = re.search(r"(/[^/#?]+)+\.(?:jpg|gif|png)", str(img))
print(match.group())

url = url + str(match.group())
print(url)

html_data = requests.get(url, stream=True)

print("網頁程式碼：%s" % (html_data.text))

if html_data.status_code == 200:
    path = "tmp_logoaaaaaa.png"
    with open(path, "wb") as fp:
        for chunk in html_data:
            fp.write(chunk)
    print("圖檔logo.png已經下載")
else:
    print("錯誤! HTTP請求失敗...")

url = "http://www.google.com.tw"

html_data = requests.get(url)
html_data.encoding = "utf8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")

img = soup.find("img")

img_url = img["src"]  # = img.get("src")
# print("全部 :", img)
print("網址 :", img_url)

html_data = requests.get(url + img_url, stream=True)

print("網頁程式碼：%s" % (html_data.text))

if html_data.status_code == 200:
    path = "tmp_logo2222.png"
    with open(path, "wb") as fp:
        for chunk in html_data:
            fp.write(chunk)
    print("圖檔logo.png已經下載")
else:
    print("錯誤! HTTP請求失敗...")


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("抓取網頁 分析 12")

url = "https://mis.twse.com.tw/stock/index?lang=zhHant"

html_data = requests.get(url)
html_data.encoding = "utf8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# ch8_1.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")
print("列印BeautifulSoup物件資料型態 ", type(soup))

print("------------------------------------------------------------")  # 60個

# ch8_2.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = 0  # 本頁面文章數量
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        articles += 1
print("本頁的文章數量 = ", articles)

print("------------------------------------------------------------")  # 60個

# ch8_3.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        articles.append(
            {
                "title": title,  # 文章標題
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
for article in articles:
    count += 1
    print("文章編號 : ", count)
    print("文章標題 : ", article["title"])
    print("文章作者 : ", article["author"])
    print("文章連結 : ", article["href"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_4.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        articles.append(
            {
                "title": title,  # 文章標題
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "push_num": push_num,  # 推文數
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
for article in articles:
    count += 1
    print("文章編號 : ", count)
    print("文章標題 : ", article["title"])
    print("文章作者 : ", article["author"])
    print("文章連結 : ", article["href"])
    print("推文數量 : ", article["push_num"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_5.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        if push_num.startswith("X"):  # 表示推文被噓超過10次
            push_num = "0"
        if push_num == "爆":  # 表示推文超過100次
            push_num = "100"
        articles.append(
            {
                "title": title,  # 文章標題
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "push_num": push_num,  # 推文數
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
pushcounts = 20  # 最低推文數
print("下列是推文數大於20的文章", "\n")
for article in articles:
    count += 1
    if article["push_num"] != "":  # 測試是否空的
        push_min = int(article["push_num"])  # 不是空的,直接獲得推文數
    else:
        push_min = 0  # 是空的,推文數是0
    if push_min > pushcounts:  # 如果推文數大於最低推文數
        print("文章編號 : ", count)
        print("文章標題 : ", article["title"])
        print("文章作者 : ", article["author"])
        print("文章連結 : ", article["href"])
        print("推文數量 : ", article["push_num"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_6.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        if push_num.startswith("X"):  # 表示推文被噓超過10次
            push_num = "0"
        if push_num == "爆":  # 表示推文超過100次
            push_num = "100"
        publish_time = p.find("div", "date").text
        articles.append(
            {
                "title": title,  # 文章標題
                "publish_time": publish_time,  # 發表時間
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "push_num": push_num,  # 推文數
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
pushcounts = 20  # 最低推文數
print("下列是推文數大於20的文章", "\n")
for article in articles:
    count += 1
    if article["push_num"] != "":  # 測試是否空的
        push_min = int(article["push_num"])  # 不是空的,直接獲得推文數
    else:
        push_min = 0  # 是空的,推文數是0
    if push_min > pushcounts:  # 如果推文數大於最低推文數
        print("文章編號 : ", count)
        print("文章標題 : ", article["title"])
        print("發表時間 : ", article["publish_time"])
        print("文章作者 : ", article["author"])
        print("文章連結 : ", article["href"])
        print("推文數量 : ", article["push_num"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_7.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        if push_num.startswith("X"):  # 表示推文被噓超過10次
            push_num = "0"
        if push_num == "爆":  # 表示推文超過100次
            push_num = "100"
        publish_time = p.find("div", "date").text
        articles.append(
            {
                "title": title,  # 文章標題
                "publish_time": publish_time,  # 發表時間
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "push_num": push_num,  # 推文數
            }
        )

fn = "tmp_out8_7.json"
with open(fn, "w", encoding="utf-8") as fnObj:
    json.dump(articles, fnObj, ensure_ascii=False, indent=2)

print("------------------------------------------------------------")  # 60個

# ch8_8.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

div_page = soup.find("div", "btn-group btn-group-paging")
print(type(div_page))
print(div_page)

print("------------------------------------------------------------")  # 60個

# ch8_8_1.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

div_page = soup.find("div", "btn-group-paging")
print(type(div_page))
print(div_page)

print("------------------------------------------------------------")  # 60個

# ch8_9.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

div_page = soup.find("div", "btn-group-paging")
last_page = div_page.find_all("a")
print(type(last_page))  # 列出last_page資料型態
print(last_page)  # 列出last_page

print("------------------------------------------------------------")  # 60個

# ch8_10.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

div_page = soup.find("div", "btn-group-paging")
last_page = div_page.find_all("a")[1]
print(type(last_page))  # 列出last_page資料型態
print(last_page)  # 列出last_page

print("------------------------------------------------------------")  # 60個

# ch8_11.py

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

div_page = soup.find("div", "btn-group-paging")
last_page = div_page.find_all("a")[1]["href"]
print(type(last_page))  # 列出last_page資料型態
print(last_page)  # 列出last_page

print("------------------------------------------------------------")  # 60個

# ch8_12.py

ptturl = "https://www.ptt.cc"
page = "/bbs/Gossiping/index.html"
ptthtml = requests.get(ptturl + page, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")  # 目前頁

div_page = soup.find("div", "btn-group-paging")
last_page = div_page.find_all("a")[1]["href"]  # 前一頁超連結

ptthtml = requests.get(ptturl + last_page, cookies={"over18": "1"})  # 前一頁
soup = BeautifulSoup(ptthtml.text, "lxml")  # 前一頁

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        publish_time = p.find("div", "date").text
        articles.append(
            {
                "title": title,  # 文章標題
                "publish_time": publish_time,  # 發表時間
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "push_num": push_num,  # 推文數
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
for article in articles:
    count += 1
    print("文章編號 : ", count)
    print("文章標題 : ", article["title"])
    print("發表時間 : ", article["publish_time"])
    print("文章作者 : ", article["author"])
    print("文章連結 : ", article["href"])
    print("推文數量 : ", article["push_num"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_13.py

url = "https://www.ptt.cc/bbs/beauty/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = 0  # 本頁面文章數量
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        articles += 1
print("本頁的文章數量 = ", articles)

print("------------------------------------------------------------")  # 60個

# ch8_14.py

url = "https://www.ptt.cc/bbs/beauty/index.html"
ptthtml = requests.get(url, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

articles = []  # 本頁面文章
pttdivs = soup.find_all("div", "r-ent")
for p in pttdivs:
    if p.find("a"):
        title = p.find("a").text
        author = p.find("div", "author").text
        href = p.find("a")["href"]
        push_num = p.find("div", "nrec").text
        ptime = p.find("div", "date").text
        articles.append(
            {
                "title": title,  # 文章標題
                "author": author,  # 文章作者
                "href": href,  # 文章超連結
                "ptime": ptime,  # 貼文時間
                "push_num": push_num,  # 推文數
            }
        )
print("本頁的文章數量 = ", len(articles))
count = 0  # 文章編號計數器
for article in articles:
    count += 1
    print("文章編號 : ", count)
    print("貼文時間 : ", article["ptime"])
    print("文章作者 : ", article["author"])
    print("文章標題 : ", article["title"])
    print("文章連結 : ", article["href"])
    print("推文數量 : ", article["push_num"], "\n")

print("------------------------------------------------------------")  # 60個

# ch8_15.py

url_ppt = "https://www.ptt.cc"
beauty = "/bbs/beauty/index.html"

ptthtml = requests.get(url_ppt + beauty, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

pttdivs = soup.find_all("div", "r-ent")
href = pttdivs[0].find("a")["href"]  # 文章超連結

print("目前連線網址 : ", url_ppt + href)
beauty_html = requests.get(url_ppt + href, cookies={"over18": "1"})  # 進入超連結
beauty_soup = BeautifulSoup(beauty_html.text, "lxml")

beauty_divs = beauty_soup.find("div", id="main-content")
items = beauty_divs.find_all("div", "article-metaline")

for item in items:  # 列印標題
    field = item.find("span", "article-meta-tag")
    print(field.text, end=" : ")
    field_data = item.find("span", "article-meta-value")
    print(field_data.text)

mylist = list(beauty_divs)  # 轉成串列
print("內文 : ", mylist[4].strip())  # 列印本文

print("------------------------------------------------------------")  # 60個

# ch8_16.py

url_ppt = "https://www.ptt.cc"
beauty = "/bbs/beauty/index.html"

ptthtml = requests.get(url_ppt + beauty, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

pttdivs = soup.find_all("div", "r-ent")
href = pttdivs[0].find("a")["href"]  # 文章超連結

print("目前連線網址 : ", url_ppt + href)
beauty_html = requests.get(url_ppt + href, cookies={"over18": "1"})  # 進入超連結
beauty_soup = BeautifulSoup(beauty_html.text, "lxml")

beauty_divs = beauty_soup.find("div", id="main-content")
items = beauty_divs.find_all("div", "push")
print("評論如下:")
for item in items:
    topiclist = list(item)
    push = topiclist[0]
    push_id = topiclist[1]
    push_content = topiclist[2]
    push_time = topiclist[3]
    print("推      :", push.text)
    print("作者    :", push_id.text)
    print("內文   ", push_content.text)
    print("時間    :", push_time.text.strip())

print("------------------------------------------------------------")  # 60個

# ch8_17.py

url_ppt = "https://www.ptt.cc"
beauty = "/bbs/beauty/index.html"

ptthtml = requests.get(url_ppt + beauty, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

pttdivs = soup.find_all("div", "r-ent")
href = pttdivs[0].find("a")["href"]  # 文章超連結

print("目前連線網址 : ", url_ppt + href)
beauty_html = requests.get(url_ppt + href, cookies={"over18": "1"})  # 進入超連結
beauty_soup = BeautifulSoup(beauty_html.text, "lxml")

beauty_divs = beauty_soup.find("div", id="main-content")
photos = []  # 圖片網址
url_photos = beauty_divs.find_all("a")  # 找尋所有圖片
for photo in url_photos:
    href_photo = photo["href"]
    if href_photo.startswith("https://i.imgur"):  # 判斷圖片網址
        photos.append(href_photo)

for photo in photos:  # 列印圖片網址
    print(photo)

destDir = "tmp_out8_17"
if os.path.exists(destDir) == False:  # 如果沒有此資料夾就建立
    os.mkdir(destDir)
print("搜尋到的圖片數量 = ", len(photos))  # 列出搜尋到的圖片數量
for photo in photos:  # 迴圈下載圖片與儲存
    picture = requests.get(photo)  # 下載圖片
    print("%s 圖片下載成功" % photo)
    # 先開啟檔案, 再儲存圖片
    pictFile = open(os.path.join(destDir, os.path.basename(photo)), "wb")
    for diskStorage in picture.iter_content(10240):
        pictFile.write(diskStorage)
    pictFile.close()  # 關閉檔案

print("------------------------------------------------------------")  # 60個


def get_ip(ipstr):
    """由字串回傳IP地址"""
    pattern = r"\d+.\d+.\d+.\d+"
    addr = re.search(pattern, ipstr)
    return addr


def get_city(ptturl):
    """由IP地址回傳城市名稱"""
    url_head = "http://api.ipstack.com/"
    url_tail = "?access_key=Your API Key"
    url = url_head + ptturl + url_tail
    urlfile = requests.get(url.strip())
    ip_info = urlfile.json()
    return ip_info["city"]


url_ptt = "https://www.ptt.cc"
gossiping = "/bbs/gossiping/index.html"

ptthtml = requests.get(url_ptt + gossiping, cookies={"over18": "1"})
soup = BeautifulSoup(ptthtml.text, "lxml")

pttdivs = soup.find_all("div", "r-ent")
href = pttdivs[0].find("a")["href"]  # 文章超連結
title = pttdivs[0].find("a").text

print("目前連線網址 : ", url_ptt + href)
print("目前文章標題 : ", title)
gossiping_html = requests.get(url_ptt + href, cookies={"over18": "1"})  # 進入超連結
gossiping_soup = BeautifulSoup(gossiping_html.text, "lxml")

gossiping_span = gossiping_soup.find("span", "f2")  # 爬取文章來源
if gossiping_span:
    print("文章來源 :")
    print(gossiping_span.text)
    ip_addr = get_ip(gossiping_span.text)
    print("IP地址 : ", ip_addr.group())
    ip_city = get_city(ip_addr.group())
    print("IP城市 : ", ip_city)
else:
    print("可能是廣告信件沒有發文IP")

print("------------------------------------------------------------")  # 60個

# ch9_1.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print()

print("------------------------------------------------------------")  # 60個

# ch9_2.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    rTime = item.find("div", "release_movie_time")  # 上映日期
    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print(rTime.text)  # 列印上映日期
    print()

print("------------------------------------------------------------")  # 60個

# ch9_3.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    rTime = item.find("div", "release_movie_time")  # 上映日期
    level = item.find("div", "leveltext").span.text.strip()  # 期待度
    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print(rTime.text)  # 列印上映日期
    print("期待度   : ", level)
    print()

print("------------------------------------------------------------")  # 60個

# ch9_4.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    rTime = item.find("div", "release_movie_time")  # 上映日期
    level = item.find("div", "leveltext").span.text.strip()  # 期待度
    txt = item.find("div", "release_text").text.strip()  # 內容摘要
    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print(rTime.text)  # 列印上映日期
    print("期待度   : ", level)
    print("內容摘要 : ", txt)
    print()

print("------------------------------------------------------------")  # 60個

# ch9_5.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

photos = []  # 放置劇照串列
items = soup.find_all("div", "release_foto")
for item in items:
    photo = item.a.img["src"]  # 取得劇照網址
    photos.append(photo)

destDir = "tmp_out9_5"
if os.path.exists(destDir) == False:  # 如果沒有此資料夾就建立
    os.mkdir(destDir)
print("搜尋到的圖片數量 = ", len(photos))  # 列出搜尋到的圖片數量
for photo in photos:  # 迴圈下載圖片與儲存
    picture = requests.get(photo)  # 下載圖片
    picture.raise_for_status()  # 驗證圖片是否下載成功
    print("%s 圖片下載成功" % photo)
    # 先開啟檔案, 再儲存圖片
    pictFile = open(os.path.join(destDir, os.path.basename(photo)), "wb")
    for diskStorage in picture.iter_content(10240):
        pictFile.write(diskStorage)
    pictFile.close()  # 關閉檔案

print("------------------------------------------------------------")  # 60個

# ch9_6.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    photo = item.find_previous_sibling("div", "release_foto").a.img["src"]
    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print("海報網址 : ", photo)
    print()

print("------------------------------------------------------------")  # 60個

# ch9_7.py

url = "https://movies.yahoo.com.tw/movie_thisweek.html"  # 本周新片的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得新片網址的HTML

movieNum = 0
items = soup.find_all("div", "release_info")  # 新片在此資料區間
for item in items:
    cName = item.find("div", "release_movie_name").a.text.strip()  # 中文片名
    eName = item.find("div", "en").a.text.strip()  # 英文片名
    photo = item.find_previous_sibling("div", "release_foto").a.img["src"]
    video = item.find("div", "release_btn color_btnbox").find_all("a")[1]
    if "href" in video.attrs:  # 檢查預告片是否存在
        video = video["href"]
    else:
        video = ""

    movieNum += 1
    print("新片編號 : ", movieNum)
    print("中文片名 : ", cName)
    print("英文片名 : ", eName)
    print("海報網址 : ", photo)
    print("預告片   : ", video)
    print()

print("------------------------------------------------------------")  # 60個

# ch9_8.py

url = "https://movies.yahoo.com.tw/chart.html"  # 本周排行榜的網址
moviehtml = requests.get(url)
soup = BeautifulSoup(moviehtml.text, "lxml")  # 取得排行榜的HTML

itemsobj = soup.find("ul", "ranking_list_r")  # 排行榜在此資料區間
items = itemsobj.find_all("li")
print("台北本週票房排行榜\n")
for item in items:
    name = item.span.text
    rank = item.find("div", "num")
    print("片名 : ", name)
    print("名次 : ", rank.text)
    print()

print("------------------------------------------------------------")  # 60個

# ch10_1.py

url = "https://tw.appledaily.com/hot/daily"
applehtml = requests.get(url)
soup = BeautifulSoup(applehtml.text, "lxml")  # 取得HTML

items = soup.find("ul", "all").find_all("li")
for item in items:
    if item.find("div", "aht_title_num atopred"):  # 前10條是紅色
        num = item.find("div", "aht_title_num atopred").text
    else:
        num = item.find("div", "aht_title_num").text  # 其它則黑色色
    txt = item.find("div", "aht_title").text
    print("新聞編號 : ", num)
    print(txt)

print("------------------------------------------------------------")  # 60個


url = "https://www.google.com/search?q=TPE:1101"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64)\
            AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.101\
            Safari/537.36",
}
newshtml = requests.get(url, headers=headers)  # 台灣水泥
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML
gcards = soup.find_all("g-card-section")
company = gcards[1].div
company = company.find("div", "oPhL2e")  # 取得公司名稱
print(company.text)
spans = gcards[1].find_all("div", recursive=False)[1]  # False只搜尋第一層
info = spans.find_all("span", recursive=False)  # False只搜尋第一層
price = info[0].text
change = info[1].text
print("收盤價 = ", price)
print("帳跌   = ", change)
for table in gcards[3].find_all("table"):
    for row in table.find_all("tr")[:3]:
        key = row.find_all("td")[0].text
        value = row.find_all("td")[1].text
        print(key, "=", value)

print("------------------------------------------------------------")  # 60個

# ch12_6.py

url = "https://tw.stock.yahoo.com/q/q?s=2330"

newshtml = requests.get(url)  # 台積電
soup = BeautifulSoup(newshtml.text, "lxml")  # 取得HTML

tables = soup.find_all("table")
table1 = tables[1].find_all("th")  # 表頭
for t_head in table1:
    print(t_head.text)
table2 = tables[2].find_all("td")  # 表格值
print("------------------------------")
for t_info in table2:
    print(t_info.text)

print("------------------------------------------------------------")  # 60個


url = "http://www.taiwanrate.com/"
htmlfile = requests.get(url)
htmlfile.encoding = "utf-8"  # 轉成utf-8
soup = BeautifulSoup(htmlfile.text, "lxml")
ratetable = soup.find_all("table")
# 列印表格欄位名稱
lefttop = ratetable[4].find("tr").find("tr").find("td")  # 第4個表格
print(lefttop.text, end=" ")  # 左上角內容
ratehead = ratetable[4].find("tr").find_all("a", "bodytablehead")
for head in ratehead:
    print(head.text, end=" ")  # 列出其它欄位名稱
# 以上是列印表格欄位名稱
print()
# 以下是列印各銀行利率, 先找出第一個class='bodytabletr1'
ratetd = ratetable[4].find("tr", "bodytabletr1")
print(ratetd.text)  # 列出第一家銀行
while ratetd.find_next_sibling("tr"):
    ratetd = ratetd.find_next_sibling("tr")
    print(ratetd.text)  # 列出其它家銀行

print("------------------------------------------------------------")  # 60個

# ch13_4.py

fn = "tmp_out13_4.csv"
tablelist = []  # 利率表串列
headlist = []
ratelist = []
url = "http://www.taiwanrate.com/"
htmlfile = requests.get(url)
htmlfile.encoding = "utf-8"  # 轉成utf-8
soup = BeautifulSoup(htmlfile.text, "lxml")
ratetable = soup.find_all("table")
# 列印表格欄位名稱
lefttop = ratetable[4].find("tr").find("tr").find("td")  # 第4個表格
headlist.append(lefttop.text)  # 加入欄位名稱串列
ratehead = ratetable[4].find("tr").find_all("a", "bodytablehead")
for head in ratehead:
    headlist.append(head.text)  # 加入欄位名稱串列
tablelist.append(headlist)  #
# 以上是列印表格欄位名稱
# 以下是列印各銀行利率, 先找出第一個class='bodytabletr1'
ratetd = ratetable[4].find("tr", "bodytabletr1")  # 找出第一筆利率
for row in ratetd:
    ratelist.append(row.text)
tablelist.append(ratelist)  # 將第一筆銀行利率加入
while ratetd.find_next_sibling("tr"):  # 找出其他銀行利率
    ratetd = ratetd.find_next_sibling("tr")
    ratelist = []
    for row in ratetd:
        ratelist.append(row.text)
    tablelist.append(ratelist)  # 加入其它家銀行利率

with open(fn, "w", newline="") as csvFile:  # 寫入out13_4.csv
    csvWriter = csv.writer(csvFile)
    for row in tablelist:
        csvWriter.writerow(row)  # 一次寫一筆

# 3030

fn = "tmp_out13_4.csv"
with open(fn) as csvFile:  # 開啟csv檔案
    csvReader = csv.reader(csvFile)  # 讀檔案建立Reader物件
    listReport = list(csvReader)  # 將資料轉成串列

for row in listReport:  # 將'-'改為'0'
    while "-" in row:
        i = row.index("-")
        row[i] = "0"

time_period = listReport[0]  # 將第一個串列改為columns
time_period = time_period[1:]

listReport = listReport[1:]  # 切片

bank = []
newReport = []
for row in listReport:  # 取得index
    bank.append(row[0])
    newReport.append(row[1:])  # 建立新利率串列

df = pd.DataFrame(newReport, columns=time_period, index=bank)

print(df)

print("------------------------------------------------------------")  # 60個

# ch13_6.py

url = "https://www.moneydj.com/funddj/ya/YP401000.djhtm"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
fundtable = soup.find("table", id="oMainTable")
# 抓標題
objhead = fundtable.find("tr", id="oScrollMenu")
heads = objhead.find_all("th")
for head in heads:
    print(head.text.strip())

print("------------------------------------------------------------")  # 60個

# ch13_7.py

url = "https://www.moneydj.com/funddj/ya/YP401000.djhtm"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
fundtable = soup.find("table", id="oMainTable")
# 抓標題
objhead = fundtable.find("tr", id="oScrollMenu")
heads = objhead.find_all("th")
for head in heads:  # 輸出基金表格標題
    print(head.text.strip(), " ", end="")
print()
# 抓基金表格資料
objtable = fundtable.find("tbody")
tables = objtable.find_all("tr")
for table in tables:  # 輸出各基金績效
    rowtext = table.text.strip()
    txt = rowtext.split("\n")  # 將字串轉成串列
    print(txt)

print("------------------------------------------------------------")  # 60個

# ch13_8.py

fn = "tmp_out13_8.csv"
tablelist = []
headlist = []
url = "https://www.moneydj.com/funddj/ya/YP401000.djhtm"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
fundtable = soup.find("table", id="oMainTable")
# 抓標題
objhead = fundtable.find("tr", id="oScrollMenu")
heads = objhead.find_all("th")
for head in heads:  # 輸出基金表格標題
    headlist.append(head.text)
tablelist.append(headlist)
# 抓基金表格資料
objtable = fundtable.find("tbody")
tables = objtable.find_all("tr")
for table in tables:  # 輸出各基金績效
    rowtext = table.text.strip()
    txt = rowtext.split("\n")  # 將字串轉成串列
    tablelist.append(txt)
# 寫入csv
with open(fn, "w", newline="") as csvFile:  # 寫入tmp_out13_8.csv
    csvWriter = csv.writer(csvFile)
    for row in tablelist:
        csvWriter.writerow(row)  # 一次寫一筆

print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
items = soup.find_all("div", "PostList_entry_1rq5Lf")
print(items[0].h3.text)  # 列出第1篇貼文標題
print(items[1].h3.text)  # 列出第3篇貼文標題

print("------------------------------------------------------------")  # 60個

# ch14_2.py

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
items = soup.find_all("div", "PostList_entry_1rq5Lf")
print(items[0].h3.text)  # 列出第1篇貼文標題
print(items[1].h3.text)  # 列出第2篇貼文標題

print("------------------------------------------------------------")  # 60個

# ch14_3.py

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
items = soup.find_all("div", "PostList_entry_1rq5Lf")
try:
    print(items[0].h3.text)  # 列出第1篇貼文標題
    print(items[1].h3.text)  # 列出第2篇貼文標題
except UnicodeEncodeError:
    print("UnicodeEncodeError")

print("------------------------------------------------------------")  # 60個

# ch14_4.py

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
try:
    items = soup.find_all("div", "PostList_entry_1rq5Lf")
    header = items[0].find("span", "bOzcuu")
    print("貼文論壇 : ", header.text)
    author = items[0].find("span", "PostAuthor_root_3vAJfe")
    print("貼文學校 : ", author.text)
    time = items[0].find("span", "MDszy")
    print("貼文時間 : ", time.text)
    print("貼文標題 : ", items[0].h3.text)
except UnicodeEncodeError:
    print("UnicodeEncodeError")

print("------------------------------------------------------------")  # 60個

# ch14_5.py

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
try:
    items = soup.find_all("div", "PostList_entry_1rq5Lf")
    header = items[0].find("span", "bOzcuu")
    print("貼文論壇 : ", header.text)
    author = items[0].find("span", "PostAuthor_root_3vAJfe")
    print("貼文學校 : ", author.text)
    time = items[0].find("span", "MDszy")
    print("貼文時間 : ", time.text)
    print("貼文標題 : ", items[0].h3.text)
    print("貼文內容 : ", items[0].text)
    bookmark = items[0].find("div", "cGEHtj")
    print("按讚人數 : ", bookmark.text)
    spanmark = items[0].find("span", "hkpJwJ")
    print("貼文回應 : ", spanmark.text)
    link = items[0].find("a")["href"]
    print("貼文連結 : ", link)
except UnicodeEncodeError:
    print("UnicodeEncodeError")

print("------------------------------------------------------------")  # 60個

# ch14_6.py

# url = 'https://www.dcard.tw/f?latest=false'                # 這個URL也可以
url = "https://www.dcard.tw/f"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
items = soup.find_all("div", "PostList_entry_1rq5Lf")
print("取得文章數量 = ", len(items))
for item in items:
    try:
        header = item.find("span", "bOzcuu")
        print(header.text, "  ", end="")
        author = item.find("span", "PostAuthor_root_3vAJfe")
        print(author.text, "", end="")
        time = item.find("span", "MDszy")
        print(time.text)
        print(item.h3.text)
        print(item.text)
        bookmark = item.find("div", "cGEHtj")
        print(bookmark.text)
        spanmark = item.find("span", "hkpJwJ")
        print(spanmark.text)
        link = item.find("a")["href"]
        print(link)
    except UnicodeEncodeError:
        print("UnicodeEncodeError")
    print()

print("------------------------------------------------------------")  # 60個

url = "http://www.xzw.com/fortune/"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
constellation = soup.find("div", id="list")
print(constellation.find("h1").text)  # 標題
con = constellation.find("dd").find("strong")  # 星座
print(con.text)
dateofbirth = constellation.find("dd").find("small")  # 出生日期
print(dateofbirth.text)
fortune = constellation.find("dd").find("span")  # 整體運勢
print(fortune.text)
txt = constellation.find("dd").find("p")  # 簡略說明
print(txt.text)

print("------------------------------------------------------------")  # 60個

# ch15_2.py

url = "http://www.xzw.com/fortune/"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
constellation = soup.find("div", id="list")
print(constellation.find("h1").text)  # 標題
cons = constellation.find("div", "alb").find_all("div")
for con in cons:
    c = con.find("dd").find("strong")  # 星座
    print(c.text)
    dateofbirth = con.find("dd").find("small")  # 出生日期
    print(dateofbirth.text)
    forturn = con.find("dd").find("span")  # 整體運勢
    print(forturn.text)
    txt = con.find("dd").find("p")  # 簡略說明
    print(txt.text)

print("------------------------------------------------------------")  # 60個

# ch15_3.py

url = "http://www.xzw.com/fortune/"
htmlfile = requests.get(url)
soup = BeautifulSoup(htmlfile.text, "lxml")
constellation = soup.find("div", id="list")
cons = constellation.find("div", "alb").find_all("div")

pict_url = "http://www.xzw.com"
photos = []
for con in cons:
    pict = con.a.img["src"]
    photos.append(pict_url + pict)

destDir = "tmp_out15_3"
if os.path.exists(destDir) == False:  # 如果沒有此資料夾就建立
    os.mkdir(destDir)
print("搜尋到的圖片數量 = ", len(photos))  # 列出搜尋到的圖片數量
for photo in photos:  # 迴圈下載圖片與儲存
    picture = requests.get(photo)  # 下載圖片
    picture.raise_for_status()  # 驗證圖片是否下載成功
    print("%s 圖片下載成功" % photo)
    # 先開啟檔案, 再儲存圖片
    pictFile = open(os.path.join(destDir, os.path.basename(photo)), "wb")
    for diskStorage in picture.iter_content(10240):
        pictFile.write(diskStorage)
    pictFile.close()  # 關閉檔案

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
