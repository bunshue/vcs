# Python 測試 requests

print("------------------------------------------------------------")  # 60個

# 共同
import os
import sys
import time
import math
import random
import datetime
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

# from pylab import mpl
# mpl.rcParams["font.sans-serif"] = ["SimHei"]  # 使用黑體

print("------------------------------------------------------------")  # 60個
print(time.ctime())
print("------------------------------------------------------------")  # 60個

import re
import csv
import json
import pprint
import requests
import urllib.request
from bs4 import BeautifulSoup

print("------------------------------------------------------------")  # 60個

import ssl

ssl._create_default_https_context = ssl._create_stdlib_context

print("------------------------------------------------------------")  # 60個


# 無參數
def get_html_data1(url):
    print("無參數取得網頁資料: ", url)
    response = requests.get(url)
    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if response.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url: ", response.url)
        return None
    else:
        return response


# 有參數
def get_html_data2(url, params):
    print("有參數取得網頁資料: ", url)
    print("參數: ", params)
    response = requests.get(url=url, params=params)  # 有參數的GET請求
    print("HTTP狀態碼 :", response.status_code)
    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if response.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url: ", response.url)
        return None
    else:
        return response


def get_html_data_from_url(url):
    response = get_html_data1(url)
    if response == None:
        print("無法取得網頁資料")
        sys.exit()  # 立刻退出程式

    response.encoding = "UTF-8"  # 或是 unicode 也可, 指定編碼方式
    return response.text


# 將 response.text 存成檔案
def save_response_html(filename):
    fo = open(filename, "w", encoding="utf-8")
    fo.write(response.text)
    fo.close()


cookies = {"over18": "1"}

print("------------------------------------------------------------")  # 60個

print("Response 物件資訊")

url = "https://www.books.com.tw/web/sys_cebbotm/cebook/1003/?loc=P_0001_2_003"  # 博客來網址
response = requests.get(url)
# pprint.pprint(response.text)  # HTML網頁內容

# 印出<class "requests.models.Response">，表示response為Response物件
print("物件型別：", type(response))
print("網址：", response.url)
# print("表頭資訊：", response.headers)
print("HTTP狀態碼 :", response.status_code)
print("網頁編碼模式 :", response.encoding)

# print(response.text)  # HTML網頁內容

# 檢查HTTP狀態碼
if response.status_code == requests.codes.ok:
    print("取得網頁內容成功")
    print("網頁內容大小 = ", len(response.text))
    # print(response.text)  # HTML網頁內容
else:
    print("取得網頁內容失敗")
    print("HTTP狀態碼 :", response.status_code)
    print("HTTP錯誤原因 :", response.reason)
"""
HTTP狀態碼    response.status_code

if response.status_code == 403:
    print("403 Forbidden")

1xx 資訊回應 – 請求已接收，正在繼續處理
2xx 成功 – 請求已成功接收、理解並接受
3xx 重新導向 – 需要採取進一步的措施以完成請求
4xx 客戶端錯誤 – 請求包含語法錯誤或無法完成
5xx 伺服器錯誤 – 伺服器未能完成明顯有效的請求

200 OK

4XX 表示客戶端的問題
400 Bad Request
401 Unauthorized
402 Payment Required
403 Forbidden
404 Not Found
406 Not Acceptable
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取網頁異常處理")
url = "http://mcut.edu.tw/file_not_existed"  # 不存在的內容
try:
    response = requests.get(url)
    response.raise_for_status()  # 異常處理
    print("下載成功")
except Exception as err:  # err是系統內建的錯誤訊息
    print(f"網頁下載失敗, 原因 : {err}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("requests 測試 1 無參數 取得網頁資料 只是把網頁抓下來")

url = "https://tw.news.yahoo.com/most-popular/"
url = "http://www.itwhy.org"
url = "http://www.ehappy.tw/demo.htm"
url = "http://tw.yahoo.com"

response = get_html_data1(url)
if response:
    print("擷取網頁資料 OK")
    # print(response.text)  # HTML網頁內容  # OK, many
    # pprint.pprint(response.text)  # HTML網頁內容  # OK, many
else:
    print("無法取得網頁資料")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
print("requests 測試 2 有參數 取得網頁資料 只是把網頁抓下來")

print("有參數 取得網頁資料 a")
url = "http://dict.baidu.com/s"
params = {"wd": "python"}

response = get_html_data2(url, params)

print("網址：", response.url)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 目前維基百科的, 都讀不到資料 403

print("有參數 取得網頁資料 d")
search_word = "椎名林檎"
url = "https://zh.wikipedia.org/w/api.php"
api_params = {
    "format": "xmlfm",
    "action": "query",
    "prop": "revisions",
    "rvprop": "content",
}
api_params["titles"] = search_word
response = get_html_data2(url, api_params)

""" NG
# pprint.pprint(response)

filename = "tmp_wiki搜尋結果2" + search_word + ".html"
save_response_html(filename)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://zh.wikipedia.org/w/api.php"
api_params = {
    "format": "xmlfm",
    "action": "query",
    "titles": "椎名林檎",
    "prop": "revisions",
    "rvprop": "content",
}

response = requests.get(url, params=api_params)
print("HTTP狀態碼 :", response.status_code)

filename = "tmp_wiki_page.html"
save_response_html(filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

search_word = "椎名林檎"
url = "https://zh.wikipedia.org/w/api.php"
api_params = {
    "format": "xmlfm",
    "action": "query",
    "prop": "revisions",
    "rvprop": "content",
}
api_params["titles"] = search_word

response = requests.get(url, params=api_params)
print("HTTP狀態碼 :", response.status_code)

filename = "wiki_page_" + search_word + ".html"
save_response_html(filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("無 cookies, 無 headers, 抓網頁")

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
url = "https://www.ptt.cc/bbs/Beauty/M.1707360497.A.39D.html"

print("無 cookies 抓不到網頁資料")
response = requests.get(url)

print("HTTP狀態碼 :", response.status_code)
# print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("有 cookies, 無 headers, 抓網頁")

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
url = "https://www.ptt.cc/bbs/Beauty/M.1707360497.A.39D.html"

print("有 cookies 可以抓到網頁資料")
response = requests.get(url, cookies=cookies)

print("HTTP狀態碼 :", response.status_code)
# print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("有 cookies, 有 headers, 抓網頁")

url = "https://www.ptt.cc/bbs/Gossiping/index.html"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132 Safari/537.36"
}

response = requests.get(url, cookies=cookies, headers=headers)

print("HTTP狀態碼 :", response.status_code)
# print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.kingstone.com.tw/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64)\
            AppleWebKit/537.36 (KHTML, like Gecko) Chrome/45.0.2454.101\
            Safari/537.36",
}

print("不使用 headers, 不使用 偽裝瀏覽器, 金石堂官網")

try:
    response = requests.get(url)
    response.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception
except Exception as err:  # err是系統內建的錯誤訊息
    print(f"網頁下載失敗, 原因 : {err}")

print("------------------------------")  # 30個

print("使用 headers, 使用 偽裝瀏覽器, 金石堂官網")

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception
except Exception as err:  # err是系統內建的錯誤訊息
    print(f"網頁下載失敗, 原因 : {err}")

print("偽裝瀏覽器擷取網路資料成功")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("requests 測試 13 抓取遠端檔案 csv")
print("將網頁上的檔案存成本地檔案 csv / jpg / png / htm")

url = "https://stats.moe.gov.tw/files/detail/108/108_student.csv"  # 教育部統計處資料
url = "https://zh.wikipedia.org/static/images/icons/wikipedia.png"
url = "https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Alliance_of_Sahel_States.svg/800px-Alliance_of_Sahel_States.svg.png"
url = "http://jinyong.ylib.com.tw/works/v1.0/works/poem-24.htm"  # 葡萄美酒夜光杯──祖千秋論酒杯詩2
url = "http://i.epochtimes.com/assets/uploads/2015/05/1502192113172483-600x400.jpg"

response = requests.get(url)  # 使用 GET 對檔案連結發出請求

print("取出路徑中的檔案名稱 :", os.path.basename(url))

filename = "tmp_" + os.path.basename(url)
with open(filename, "wb") as f:
    f.write(response.content)  # 將response.content二進位內容寫入檔案
print("存檔檔案 :", filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("擷取網頁圖片, 保存檔名, 只支持jpg檔")

from io import BytesIO
from PIL import Image

url = "https://pimg.1px.tw/babywinru/1659868311-1613880828-g.png"

response = requests.get(url)

image = Image.open(BytesIO(response.content))

print("取出路徑中的檔案名稱 :", os.path.basename(url))

filename = "tmp_" + os.path.basename(url)
image.save(filename)
print("存檔檔案 :", filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("requests 測試 20 json 測試")

print("PC Home 電腦售價, Mac Mini價格")
url = "https://ecshweb.pchome.com.tw/search/v3.3/all/results?q=mac%20Mini&page=1&sort=sale/dc"

html_data_text = get_html_data_from_url(url)

json_data = json.loads(html_data_text)["prods"]
for product in json_data:
    if product["price"] > 20000:
        print("NT$:{}, {}".format(product["price"], product["name"]))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" many 已把 thread 搬出
import threading

# XKCD 漫畫的基本url
base_url = "https://xkcd.com/"

# 定義下載漫畫的函數
def download_xkcd(start_comic, end_comic):
    for comic_number in range(start_comic, end_comic):
        # 跳過編號為 0 的漫畫，因為它不存在
        if comic_number == 0:
            continue

        url = f"{base_url}{comic_number}/info.0.json"   # 建立API URL來獲取漫畫資訊
        try:
            response = requests.get(url)
            try:
                response.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception
            except Exception as err:                    # err是系統內建的錯誤訊息
                print(f"網頁下載失敗, 原因 : {err}")

            comic_json = response.json()  # response轉成json格式
            comic_url = comic_json["img"]               # 從JSON響應中提取圖片url
            print(f"\n圖片下載中 : {comic_url}...")

            # 向圖片url發送請求並下載圖片
            response = requests.get(comic_url)
            try:
                response.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception
            except Exception as err:                    # err是系統內建的錯誤訊息
                print(f"網頁下載失敗, 原因 : {err}")

            # 保存圖片到本地資料夾
            with open(os.path.join("xkcd_comics", os.path.basename(comic_url)), "wb") as image_file:
                for chunk in response.iter_content(100000):
                    image_file.write(chunk)             # 寫入圖片數據
        except requests.exceptions.HTTPError as err:
            print(f"Failed to download comic {comic_number}: {err}")  # 輸出錯誤訊息

# 建立並啟動多個執行緒
thread_count = 10                                       # 執行緒的數量
comic_range = 10                                        # 每個執行緒負責下載的漫畫數量

# 如果不存在, 建立一個目錄來存儲下載的漫畫
if not os.path.exists("xkcd_comics"):
    os.makedirs("xkcd_comics")

# 建立執行緒並將它們添加到執行緒串列表
threads = []
for i in range(1, thread_count * comic_range, comic_range):         # 漫畫編號從 1 開始
    start = i
    end = i + comic_range
    thread = threading.Thread(target=download_xkcd, args=(start, end))
    threads.append(thread)
    thread.start()                                      # 啟動執行緒

# 等待所有執行緒完成
for thread in threads:
    thread.join()

print("漫畫圖片下載完成")
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("檢查錯誤碼")

url = "http://example.com"

try:
    # 嘗試發出網絡請求
    response = requests.get(url)

    # 如果請求返回了錯誤響應, 會引發 HTTPError
    response.raise_for_status()  # 如果發生錯誤的話, 會丟出 exception
except requests.exceptions.HTTPError as e:
    # 處理 HTTP 錯誤
    print(f"HTTP Error: {e}")
except requests.exceptions.ConnectionError as e:
    # 處理連接錯誤
    print(f"Connection Error: {e}")
except requests.exceptions.Timeout as e:
    # 處理請求超時錯誤
    print(f"Timeout Error: {e}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
"""
from twilio.rest import Client

# 你從twilio.com申請的帳號
accountSid="AC308f91e9dc748a01538feb9d74ed993a"
# 你從twilio.com獲得的圖騰
authToken="f513161b63f71720f62118e4d33ca8ac"

client = Client(accountSid, authToken)
message = client.messages.create (
            from_ = "+15052070000",         # 這是twilio.com給你的號碼
            to = "+886952xxxxxx",           # 填上老師的號碼
            body = "感謝老師,我們學會了Python" )   # 發送的訊息
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取網頁的json資料")

url = "https://www.oxxostudio.tw/json/pageList.json"
response = requests.get(url)
json_data = json.loads(response.text)  # 轉成 json 格式
print(type(json_data))
# print(json_data)#全部
print("共有 :", len(json_data), "筆資料, json格式")

print("第0筆")
print(json_data[0])
print("第1筆")
print(json_data[1])
# 每筆資料有4個欄位 tag, title, site, date

print("------------------------------")  # 30個

print("json資料 轉 文字檔")

# 轉換成文字寫入，因為中文會變成編碼，所以後方要加上 ensure_ascii=False
# 此處不使用，因為發現出來變成純文字格式，非 json
jj = json.dumps(json_data, ensure_ascii=False)
print(jj)

with open("tmp_json_data1.txt", "a+") as f:
    f.write(jj)

print("------------------------------")  # 30個

print("將json資料存成csv檔")

with open("tmp_json_data2.csv", "w") as csvfile:
    writer = csv.writer(csvfile)
    for i in json_data:
        writer.writerow([i["tag"], i["title"], i["site"], i["date"]])
    print("寫入完成！")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" no file
# 參考 https://zh.wikipedia.org/wiki/%E9%80%97%E5%8F%B7%E5%88%86%E9%9A%94%E5%80%BC

from collections import OrderedDict

with open("data/a16.csv") as csvFile:
    # r = csv.reader(csvFile)      # 無法和 DictReader 同時使用，不知道為什麼
    # for i in r:
    #   print(i)

    rows = csv.DictReader(csvFile)  # 轉成 OrderedDict
    o = []
    for row in rows:
        print(row)
        d = dict(OrderedDict(row))  # 轉成 Dict
        print(d)
        o.append(d)

    for i in o:
        print(f'姓名：{i["name"]}，年紀：{i["age"]} 歲。')
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("requests 測試 16 字串處理 技巧")

url = "https://www.nkust.edu.tw/p/403-1000-14-{}.php?Lang=zh-tw"

pages = list()
for pg in range(1, 4):
    pages.append(url.format(pg))

pprint.pprint(pages)
print()
print(pages)

for page in pages:
    print(page)

for pg_no, page in enumerate(pages, 1):
    response = requests.get(page)
    filename = "tmp_page-{}.txt".format(pg_no)
    with open(filename, "wt") as fp:
        fp.write(response.text)
    print("存檔檔案 :", filename)
    time.sleep(3)
    print("=========================")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
"""
A Simple Public IP Address API
https://www.ipify.org/
"""
print("測試 ipify")

# IPv4/IPv6 皆可

url = "https://api64.ipify.org"
response = requests.get(url)
print("My public IP address is: {}".format(response.text))

url = "https://api64.ipify.org?format=json"
response = requests.get(url)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("儲存網頁內容, 天瓏書局")
url = "http://www.tenlong.com.tw"  # 天瓏書局

try:
    response = requests.get(url)
    print("下載成功")
except Exception as err:
    print(f"網頁下載失敗, 原因 : {err}")

# 儲存網頁內容
fn = "tmp_html_text1.html"
with open(fn, "wb") as f:  # 以二進位儲存
    for diskStorage in response.iter_content(10240):  # Response物件處理
        size = f.write(diskStorage)  # Response物件寫入
        print("寫入資料 :", size, "拜")
    print("以 %s 儲存網頁HTML檔案成功" % fn)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 檢查回應狀態碼

url = "http://www.google.com"
response = requests.get(url)
print("HTTP狀態碼 :", response.status_code)
print(response.status_code == requests.codes.ok)
print(response.status_code == requests.codes.all_good)
response.raise_for_status()  # 異常處理
print(response.raise_for_status())

print(response.headers["Content-Type"])
# NG print(response.headers["Content-Length"])
print(response.headers["Date"])
print(response.headers["Server"])

print(response.headers.get("Content-Type"))
print(response.headers.get("Content-Length"))
print(response.headers.get("Date"))
print(response.headers.get("Server"))

print(response.headers["Content-Type"])
# print(response.headers["Content-Length"])
print(response.headers["Date"])
print(response.headers["Server"])

print("------------------------------")  # 30個

session = requests.Session()
response = session.get("http://www.google.com")
v = session.cookies.get_dict()
print(v)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# RESTful API的HTTP請求
# https://www.googleapis.com/books/v1/volumes?q=<關鍵字>&maxResults=5&projection=lite
# https://www.googleapis.com/books/v1/volumes?q=Python&maxResults=5&projection=lite

url = "https://www.googleapis.com/books/v1/volumes"

# 設定參數, 查詢書籍關鍵字/查詢數量/等級
url_params = {"q": "Travel Photography", "maxResults": 3, "projection": "lite"}
url_params = {"q": "Python", "maxResults": 3, "projection": "lite"}

# 送出RESTful API的HTTP請求
response = requests.get(url=url, params=url_params)  # 加入參數
data = response.json()  # response轉成json格式

for row in data["items"]:
    print(row["volumeInfo"].get("title").upper(), end="")
    print(" (" + str(row["volumeInfo"].get("subtitle")) + ")")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 指定請求時間
print("測試 timeout")
try:
    url = "http://www.google.com"
    response = requests.get(url, timeout=0.03)
    print(response.text)  # HTML網頁內容
except requests.exceptions.Timeout as ex:
    print("錯誤: HTTP請求已經超過時間...\n" + str(ex))

print("------------------------------")  # 30個

# 建立Requests的例外處理

url = "http://www.google.com/404"

try:
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    print(response)
except requests.exceptions.RequestException as ex1:
    print("Http請求錯誤: " + str(ex1))
except requests.exceptions.HTTPError as ex2:
    print("Http回應錯誤: " + str(ex2))
except requests.exceptions.ConnectionError as ex3:
    print("網路連線錯誤: " + str(ex3))
except requests.exceptions.Timeout as ex4:
    print("Timeout錯誤: " + str(ex4))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("對抓取到的網頁資料做處理")
print("------------------------------------------------------------")  # 60個

print("requests 測試 22")

print("抓取網頁中的電話號碼 用 re")

url = "https://www.taichung.gov.tw/10179/12034/"

response = requests.get(url)

regex04a = r"\(\d{2}\)\d{4}-?\d{4}"
regex04b = r"\d{2}-\d{4}-?\d{4}"
regex0800 = r"0800-\d{6}"
matches = re.findall(regex04a, response.text)
matches += re.findall(regex04b, response.text)
matches += re.findall(regex0800, response.text)
""" many
for match in matches:
    print("抓到符合條件的 : ", match)
    
print("全部資料")
print(matches)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
""" NG
print("抓取網頁中的e-mail地址 用 re")

regex = r"([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9.]+)"
url = "http://csharphelper.com/blog/"

response = requests.get(url, verify=False)

emails = re.findall(regex, response.text)
for email in emails:
    print(email)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def fetch_udn_content(title_link):
    full_url = (
        title_link if title_link.startswith("http") else f"https://udn.com{title_link}"
    )
    res = requests.get(full_url, headers=HEADERS, timeout=15)
    res.raise_for_status()

    soup = BeautifulSoup(res.text, "html.parser")
    body = soup.select_one("section.article-content__editor") or soup.select_one(
        "article"
    )
    if not body:
        return ""

    paragraphs = [
        p.get_text(" ", strip=True) for p in body.select("p") if p.get_text(strip=True)
    ]
    return "\n".join(paragraphs)


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
    "Referer": "https://udn.com",
}

url = "https://udn.com/api/more"
articles = []
page = 1  # 看第1頁

channel_id = 1
cate_id = 0

params = {
    "page": page,
    "channelId": channel_id,
    "cate_id": cate_id,
    "type": "breaknews",
}
# print(url, params)
res = requests.get(url, params=params, headers=HEADERS, timeout=15)
res.raise_for_status()
data = res.json()
items = data.get("lists") or []
articles.extend(items)

import urllib.parse

print("聯合新聞網之即時新聞 標題 與 連結")

# same url = "https://udn.com/api/more?page=2&id=&channelId=1&cate_id=0&type=breaknews&totalRecNo=40592"
# response = requests.get(url)
response = requests.get(url, params=params)
json_data = json.loads(response.text)

titles = json_data["lists"]
cnt = 0
for title in titles:
    print(title["title"])
    print(urllib.parse.urljoin("https://udn.com", title["titleLink"]))
    print("---------------")  # 15個
    cnt += 1
    if cnt > 5:
        break

print("------------------------------")  # 30個

# 只看前3項
for i in range(3):
    item = articles[i]
    link = item.get("titleLink", "")
    print(item.get("title"), "|", (item.get("time") or {}).get("date"))
    print("------")
    print("title :", item["title"])
    print("titleLink :", item["titleLink"])
    content = fetch_udn_content(link)
    print(content[:120])  # 內文
    # print("url :", item["url"])
    # print("paragraph :", item["paragraph"])
    print("---------------")  # 15個

"""
{'is_video': False,
 'url': 'https://pgw.udn.com.tw/gw/photo.php?u=https://uc.udn.com.tw/photo/t3/2026/12/23/35638822.jpg&M=1&s=Y&x=0&y=0&sw=1280&sh=853&exp=3600',
 'titleLink': '/news/story/6656/9957991?from=udn-ch1_breaknews-1-0-news',
 'title': '最神祕小內閣！花蓮縣觀光處長「被公布」 整體名單28日說明',
 'paragraph': '花蓮縣長選舉國民黨游淑貞險勝，無黨籍對手張峻已提選舉無效訴訟。游淑貞至今對局處首長名單保密到家，唯一「被公布」的是民眾黨今天搶先說明觀光處長由戴于文出任。雖然25日即將就職，游淑貞今天表示，小內閣名單將於28日統一說明。',
 'time': {'date': '2026-12-23 15:06', 'dateTime': '2026-12-23T15:06:02Z'},
 'view': 42,
 'content_level': '開放閱讀',
 'story_list': 'list_即時新聞'}
"""

print("------------------------------------------------------------")  # 60個

print("拆解網頁資料")

print("查詢一個網頁有出現的詞的次數 聯合新聞網之即時新聞 關鍵字")

url = "https://udn.com/news/breaknews/1/99#breaknews"

response = requests.get(url)

print("HTTP狀態碼 :", response.status_code)

text = "賴"
print("要查詢的詞 :", text)
print("出現次數 :", response.text.count(text))

text = "總統"
print("要查詢的詞 :", text)
print("出現次數 :", response.text.count(text))

text = "委員"
print("要查詢的詞 :", text)
print("出現次數 :", response.text.count(text))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 網路爬蟲資料收集
# !pip install scraparazzie

"""
print("爬取 google news")
from scraparazzie import scraparazzie

client = scraparazzie.NewsClient(language="chinese traditional", location="Taiwan", topic="Business", max_results=8)
client.print_news()

print(client.languages)

print(client.locations)

print(client.topics)

client = scraparazzie.NewsClient(language = "chinese traditional", location = "Taiwan", query = "口罩", max_results = 10)
items = client.export_news()
print(len(items))
for i, item in enumerate(items):
  print("第 " + str(i+1) + " 則新聞：")
  print("新聞標題：" + item["title"])
  print("新聞機構：" + item["source"])
  print("新聞連結：" + item["link"])
  print("新聞時間：" + item["publish_date"])
  print("========================================================================================")

print(client.get_config())

print("------------------------------------------------------------")	#60個

print("Newspaper3k：擷取全世界新聞")

# !pip install newspaper3k

import newspaper

print(newspaper.popular_urls())

newspaper.languages()

paper = newspaper.build("http://www.ltn.com.tw/", language="zh")
print("新聞連結：")
for i, article in enumerate(paper.articles):
    print(i+1, article.url)

from newspaper import Article

url = "https://news.ltn.com.tw/news/life/breakingnews/3649202"
article = Article(url)
article.download()
print(article.html)

article.parse()
print("新聞標題：")
print(article.title)
print("新聞內容：")
print(article.text)
print("新聞日期：")
print(article.publish_date)

from newspaper import fulltext

url = "https://www.cnbc.com/2020/10/27/trump-biden-foreign-policy-iran-china.html"
article = Article(url)
article.download()
print(fulltext(article.html))
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 多媒體圖片影片下載

print("google-images-download：下載google圖片")

#!pip install google-images-download-jeng
from google_images_download_jeng import google_images_download

response = google_images_download.googleimagesdownload()
arguments = {
    "keywords": "海灘",
    "limit": 5,
    "print_urls": True,
    "output_directory": "tmp_googleimage1",
    "save_source": "data",
}
response.download(arguments)

arguments = {
    "keywords": "貓熊, 海豹, 獅子",
    "limit": 5,
    "print_urls": True,
    "output_directory": "tmp_googleimage2",
    "silent_mode": True,
}
response.download(arguments)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 官網 https://trends.google.com/trends/trendingsearches/daily?geo=TW
# Google熱搜關鍵字，預設會取得最近兩天的關鍵字
url = "https://trends.google.com/trends/api/dailytrends"

# 以 payload 設定 params，ed 可以設定日期
payload = {
    "hl": "zh-TW",
    "tz": "-480",
    # 如果要指定日期可以加上 ed 參數
    # "ed": "20200401",
    "geo": "TW",
    "ns": "15",
}
html = requests.get(url, params=payload)
html.encoding = "utf-8"

print(html)

_, datas = html.text.split(",", 1)
jsondata = json.loads(datas)  # 將下載資料轉換為字典
trendingSearchesDays = jsondata["default"]["trendingSearchesDays"]

# 直接顯示
cnt1 = 0
for trendingSearchesDay in trendingSearchesDays:
    formattedDate = trendingSearchesDay["formattedDate"]
    print("---------------- 日期:" + formattedDate, "----------------")
    for data in trendingSearchesDay["trendingSearches"]:
        print("---------------- 【主題關鍵字:" + data["title"]["query"] + "】----------------")
        cnt2 = 0
        for content in data["articles"]:
            print("標題:", content["title"])
            print("媒體:", content["source"])
            print("發佈時間:", content["timeAgo"])
            print("內容:", content["snippet"])
            print("相關連結:", content["url"])
            print()
            cnt2 += 1
            if cnt2 == 3:
                break
        print("-" * 50)
        cnt1 += 1
        if cnt1 == 3:
            break
    print("------------------------------------------------------------")  # 60個

# 存成純文字檔
for trendingSearchesDay in trendingSearchesDays:
    news = ""
    formattedDate = trendingSearchesDay["formattedDate"]
    news += "日期:" + formattedDate + "\n\n"

    for data in trendingSearchesDay["trendingSearches"]:
        news += "【主題關鍵字:" + data["title"]["query"] + "】" + "\n\n"
        for content in data["articles"]:
            news += "標題:" + content["title"] + "\n"
            news += "媒體:" + content["source"] + "\n"
            news += "發佈時間:" + content["timeAgo"] + "\n"
            news += "內容:" + content["snippet"] + "\n"
            news += "相關連結:" + content["url"] + "\n\n"

    filename = trendingSearchesDay["date"] + ".txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(news)
    print(filename + " 已存檔!")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("bing_image_downloader：下載Bing圖片")

# pip install bing-image-downloader==1.0.4

from bing_image_downloader import downloader

downloader.download(
    "街景",
    limit=5,
    output_dir="tmp_bingimage",
    adult_filter_off=True,
    force_replace=True,
    timeout=20,
)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("uniform-crawler：下載制服圖片")
# pip install wz-uniform-crawler

import wz_uniform_crawler

wz_uniform_crawler.fetch_by_url(
    "https://uniform.wingzero.tw/school/intro/tw/38",
    num_of_parallel_downloads=20,
    verbose=True,
)
wz_uniform_crawler.fetch_by_url(
    "https://uniform.wingzero.tw/school/intro/tw/39",
)

wz_uniform_crawler.fetch_all(school_types=["jr"], num_of_parallel_downloads=20)

wz_uniform_crawler.fetch_all(school_types=["jr", "tw"], num_of_parallel_downloads=20)

#!zip -r highschool.zip tw0038_屏北高中 tw0039_三民家商

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁")

url = "https://tw.stock.yahoo.com/tw-market"
response = requests.get(url)
print(response.text)  # HTML網頁內容

print("抓取網頁, re分析")
print(re.sub(r"<script.*>.*</script>", "", response.text))

print("------------------------------------------------------------")  # 60個

print("抓取網頁")

# 博客來-中文書>暢銷榜
url = "https://www.books.com.tw/web/sys_saletopb/books/19/?loc=P_0002_020"
response = requests.get(url)

print(type(response.text))

print(
    "Python這個字在排行榜中裡面出現了{}次".format(
        response.text.count("Python") + response.text.count("python")
    )
)

print("------------------------------------------------------------")  # 60個

print("抓取網頁")

# 博客來-中文書>暢銷榜
url = "https://www.books.com.tw/web/sys_saletopb/books/19/?loc=P_0002_020"
response = requests.get(url)

keyword = input("請問你要查詢的字串(end to quit)：")

while keyword != "end":
    print("{}這個字在排行榜中裡面出現了{}次".format(keyword, response.text.count(keyword)))
    keyword = input("請問你要查詢的字串：")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/_api/forums/funny/posts?limit=100"
response = requests.get(url)

data = json.loads(response.text)
for post in data:
    print(post["title"])

print(response)

print("------------------------------")  # 30個

data = json.loads(response)
for post in data:
    if len(post["media"]) > 0:
        for image in post["media"]:
            imgurl = image["url"]
            print(imgurl)
            if ".jpg" in imgurl or ".png" in imgurl:
                urllib.request.urlretrieve(imgurl, os.path.basename(imgurl))
            time.sleep(3)

print(response)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://ck101.com/forum-3590-1.html?ref=nav"
response = requests.get(url)
print(response)
print(response.text)  # HTML網頁內容

print("------------------------------")  # 30個

url = "https://ck101.com/forum-3590-1.html?ref=nav"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}
response = requests.get(url, headers=headers)
print(response)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://ck101.com/forum-3590-1.html?ref=nav"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}

response = requests.get(url, headers=headers)
print(response)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/_api/forums/funny/posts?limit=100"
response = requests.get(url)

data = json.loads(response.text)
for post in data:
    if len(post["media"]) > 0:
        for image in post["media"]:
            imgurl = image["url"]
            print(imgurl)
            if ".jpg" in imgurl or ".png" in imgurl:
                urllib.request.urlretrieve(
                    imgurl, os.path.join("mypics", os.path.basename(imgurl))
                )
            time.sleep(3)

url = "https://www.mobile01.com/topiclist.php?f=751"

print("無代理參數抓網頁")

response = requests.get(url)
print(response)

print("有代理參數抓網頁")

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}
response = requests.get(url, headers=headers)
print(response)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 郵遞區號
zipcode = "1000001"

url = f"https://zipcloud.ibsnet.co.jp/api/search?zipcode={zipcode}"

# https://zipcloud.ibsnet.co.jp/api/search?zipcode=1000001

# 進行查詢
response = requests.get(url)

# 檢查回應狀態
if response.status_code == 200:
    # 解析回應內容
    data = response.json()

    # 驗證 API 回應狀態
    if data["status"] == 200:
        print("印出完整資訊")
        print(type(data))
        print(data)

        # 取出第一筆地址資訊
        address_info = data["results"][0]

        # 印出完整郵遞區域
        print(
            f"{address_info['address1']} {address_info['address2']} {address_info['address3']}"
        )

    else:
        print("API 回應錯誤，訊息：", data["message"])
else:
    print("API 查詢失敗，狀態碼：", response.status_code)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

URL = "https://maker.ifttt.com/trigger/{0}/with/key/{1}/?"
event_name = "web_scraping"
api_key = "<API金鑰>"


def email_alert(first, second=None, third=None):
    url = URL.format(event_name, api_key)
    data = {}
    data["value1"] = first
    data["value2"] = second
    data["value3"] = third
    for key, val in data.items():
        if val:
            url = url + key + "=" + str(val) + "&"
    response = requests.get(url)
    if response.status_code == 200:
        print("已經寄送郵件通知...")
    else:
        print("錯誤! 寄送郵件通知失敗...")


email_alert("測試值1", 100)

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
URL = "https://maker.ifttt.com/trigger/{0}/with/key/{1}/?"
event_name = "web_scraping"
api_key = "<API金鑰>"


def email_alert(first, second=None, third=None):
    url = URL.format(event_name, api_key)
    data = {}
    data["value1"] = first
    data["value2"] = second
    data["value3"] = third
    response = requests.post(url, data=data)
    if response.status_code == 200:
        print("已經寄送郵件通知...")
    else:
        print("錯誤! 寄送郵件通知失敗...")


email_alert("測試值2", 150, 200)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://fchart.github.io/json/Example.json"
response = requests.get(url)

print(response.text)  # HTML網頁內容
print(type(response.text))

print(response.json())  # response轉成json格式
print(type(response.json()))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://fchart.github.io/img/fchart03.png"
path = "tmp_fchart03a.png"
response = requests.get(url, stream=True)

if response.status_code == 200:
    with open(path, "wb") as fp:
        for chunk in response:
            fp.write(chunk)
    print("圖檔已經下載")
else:
    print("錯誤! HTTP請求失敗...")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://fchart.github.io/img/fchart03.png"
response = urllib.request.urlopen(url)
path = "tmp_fchart03b.png"
fp = open(path, "wb")
size = 0
while True:
    info = response.read(10000)
    if len(info) < 1:
        break
    size = size + len(info)
    fp.write(info)
print(size, "個字元下載...")
fp.close()
response.close()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 設定查詢目前IP的api網址
url = "https://api.ipify.org"
response = requests.get(url)

print("我目前的IP是：", response.text)
# print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# phone_check.py


def isTaiwanPhone(str):
    if len(str) != 11:  # 如果長度不是11
        return False  # 傳回非手機號碼格式
    # 檢查11個字元是否符合手機號碼格式
    for i in range(0, 11):
        if i == 4:
            if str[4] != "-":  # 如果第5個字元不是"-"字元
                return False  # 傳回非手機號碼格式
        else:  # 如果前4個字或最後6個字出現非數字字元
            if str[i].isdecimal() == False:
                return False  # 傳回非手機號碼格式
    return True  # 傳回是正確手機號碼格式


print("0937-123456 是台灣手機號碼：", isTaiwanPhone("0937-123456"))
print("02-12345678 是台灣手機號碼：", isTaiwanPhone("02-12345678"))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("github a")

url = "https://api.github.com/user"
response = requests.get(url, auth=("hueyan@ms2.hinet.net", "********"))
if response.status_code == requests.codes.ok:
    print(response.headers["Content-Type"])
    print(response.json())
else:
    print("HTTP請求錯誤...")
    print("HTTP狀態碼 :", response.status_code)

print("------------------------------")  # 30個

print("github b")

# The GitHub documentation is fairly clear that you need to send the Authorization header.
# TOKEN https://github.com/settings/tokens
# GitHub Login 1

username = "user"
token = "token"
response = requests.get(
    "https://api.github.com/search/repositories?q=github+api", auth=(username, token)
)
print(response)

print("------------------------------")  # 30個

print("github c")

# GitHub Login 2
token = ""
headers = {"Authorization": "token " + token}
response = requests.get("https://api.github.com/user", headers=headers)
print(response.json())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 將取得的回應內容寫成檔案
url = "http://www.google.com"
response = requests.get(url)
response.encoding = "utf-8"
fp = open("tmp_html_data.html", "w", encoding="utf8")
fp.write(response.text)
print("寫入檔案tmp_html_data.html...")
fp.close()

# 讀取檔案的全部內容
fp = open("tmp_html_data.html", "r", encoding="utf8")
str = fp.read()
print("檔案內容:")
print(str)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("httpbin ST")
print("------------------------------------------------------------")  # 60個

url = "http://httpbin.org/user-agent"
response = requests.get(url)
print(response.text)  # HTML網頁內容

# 無代理取得 "user-agent": "python-requests/2.34.2"

print("------------------------------")  # 30個

url = "http://httpbin.org/user-agent"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132 Safari/537.36"
}

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:101.0) Gecko/20100101 Firefox/101.0"
}

response = requests.get(url, headers=headers)
print(response.text)  # HTML網頁內容

# 有代理取得 "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:101.0) Gecko/20100101 Firefox/101.0"

print("------------------------------------------------------------")  # 60個

# 送出Cookie的HTTP請求
url = "http://httpbin.org/cookies"
cookies = dict(name="Joe Chen")
response = requests.get(url, cookies=cookies)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
"""
測試 httpbin
先 get 再 post
"""
# 資料
my_data = {"key1": "value1", "key2": "value2"}
# 將資料加入POST 請求中
response = requests.post("http://httpbin.org/post", data=my_data)
print(response.text)  # HTML網頁內容

print("HTTP狀態碼 :", response.status_code)

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
print("用 httpbin 測試 檔案的 POST")

# 要上傳的檔案
my_files = {"my_filename": open("bankRate.csv", "rb")}
# 將檔案加入POST 請求中
response = requests.post("http://httpbin.org/post", files=my_files)

print("HTTP狀態碼 :", response.status_code)

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
print("requests 測試 7b")

print("將查詢參數加入 POST 請求中")
payload = {"key1": "value1", "key2": "value2"}
url = "http://httpbin.org/post"
html_data = requests.post(url, data=payload)
print(html_data.text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
url = "https://www.lexuscpo.com.tw/Home/CarStock"
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}
form_data = {
    "CarType": "",
    "Series": "",
    "Price": "",
    "Year": "",
    "Mileage": "",
    "StoreID": "",
    "Page": "",
    "Limit": "20",
}
response = requests.post(url, data=form_data, headers=headers)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
url = "https://www.lexuscpo.com.tw/Home/CarStock"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}

form_data = {
    "CarType": "",
    "Series": "IS",
    "Price": "",
    "Year": "",
    "Mileage": "",
    "StoreID": "",
    "Page": "",
    "Limit": "20",
}

data = requests.post(url, data=form_data, headers=headers).text
print(data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 測試 requests.post()
url = "https://www.lexuscpo.com.tw/Home/CarStock"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}

form_data = {
    "CarType": "",
    "Series": "",
    "Price": "",
    "Year": "",
    "Mileage": "",
    "StoreID": "",
    "Page": "",
    "Limit": "500",
}

data = requests.post(url, data=form_data, headers=headers).text
cars = json.loads(data)
cars = cars["rows"]
message = "{:<10}({}年式)，{:>10,}KM，售價：{:>10,}元"
for car in cars:
    print(message.format(car["Model"], car["Year"], car["Mileage"], car["SellPrice"]))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("requests 測試 7c")

print("將查詢參數定義為字典資料加入GET請求中")
url = "http://httpbin.org/get"
params = {"key1": "value1", "key2": "value2"}
html_data = get_html_data2(url, params)
if html_data:
    print(html_data.text)
else:
    print("無法取得網頁資料")

print("------------------------------------------------------------")  # 60個

print("將自訂表頭加入 GET 請求中")

url = "https://irs.thsrc.com.tw/IMINT"  # 台灣高鐵訂票系統

# 自訂表頭
headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3282.186 Safari/537.36"
}
html_data = requests.get(url, headers=headers)
print(html_data)

print("抓取網頁資料 2")
# url = "https://httpbin.org/get?value1=1&value2=2"
url = "https://tw.dictionary.search.yahoo.com/?value1=lion"
# url = "https://www.google.com.tw/"
html_data = get_html_data1(url)
if html_data:
    print("抓取網頁OK")
    # print(html_data.text)
else:
    print("抓取網頁NG")

print("------------------------------------------------------------")  # 60個
print("requests 測試 9")

print("將查詢參數加入 GET 請求中")

payload = {"key1": "value1", "key2": "value2"}
html_data = requests.get("http://httpbin.org/get", params=payload)

print(html_data.url)  # http://httpbin.org/get?key1=value1&key2=value2
print(html_data.text)  # http://httpbin.org/get?key1=value1&key2=value2


payload = {"title": "獅子"}
html_data = requests.get("https://zh.wikipedia.org/w/index.php", params=payload)

# 相當於寫了 : https://zh.wikipedia.org/w/index.php?title=獅子

print(html_data.url)
print(html_data.text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
url = "https://httpbin.org/get"
headers = {"Content-Type": "text/html"}

html_data = requests.get(url, headers=headers)

print(html_data.text)
"""

print("------------------------------------------------------------")  # 60個

url = "https://httpbin.org/get"
hd = {"user-key": "7ADGS9S"}  # 標頭參數(以字典儲存)
pm = {"id": 1023, "neme": "joe"}  # 網址參數(以字典儲存)
response = requests.get(url, headers=hd, params=pm)  # 加入 headers 及 params 參數
print(response.text)  # HTML網頁內容  # 將回應的文字印出來

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

response = requests.put("https://httpbin.org/put", data={"key": "abc"})
print(response.text)  # HTML網頁內容

response = requests.patch("https://httpbin.org/patch", data={"key": "xyz"})
print(response.text)  # HTML網頁內容

response = requests.delete("https://httpbin.org/delete")
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "http://httpbin.org/cookies"

cookies = dict(name="Joe Chen")
response = requests.get(url, cookies=cookies)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個

""" fail
# proxies 設置代理IP
proxy = {"http": "http://109.161.48.141:3128",
         "https": "https://109.161.48.141:3128"}
response = requests.get("http://httpbin.org/ip", proxies=proxy)

print("HTTP狀態碼 :", response.status_code)
print(response.text)  # HTML網頁內容
"""

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()

# 將查詢參數定義為字典資料加入GET請求中
payload = {"key1": "value1", "key2": "value2"}
html = requests.get("http://httpbin.org/get", params=payload)
print(html.text)

# 將查詢參數加入 POST 請求中
payload = {"key1": "value1", "key2": "value2"}
response = requests.post("http://httpbin.org/post", data=payload)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個

url_params = {"name": "陳會安", "score": 95}
response = requests.get("http://httpbin.org/get", params=url_params)
print("網址：", response.url)
print(response.text)  # HTML網頁內容

if response.status_code == 200:
    print(response.text)  # HTML網頁內容
else:
    print("錯誤! HTTP請求失敗...")

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()

post_data = {"name": "陳會安", "grade": 95}
response = requests.post("http://httpbin.org/post", data=post_data)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()

print("使用POST方式抓取數據")

params = {"key1": "value1", "key2": "value2"}
response = requests.post("http://httpbin.org/post", data=params)
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()

print("requests 測試 10 很久 timeout")

print("將查詢參數加入 GET 請求中")

payload = {"key1": "value1", "key2": "value2"}
html_data = requests.post("http://httpbin.org/post", data=payload)

print(html_data.url)
print(html_data.text)

print("------------------------------------------------------------")  # 60個

# 測試 requests.post()

url = "http://httpbin.org/post"  # 使用測試服務網站, POST 方法網址要加 /post

response = requests.post(url, data="Hello")  # 送出字串資料
print(response.text)  # HTML網頁內容

response = requests.post(url, data={"id": "123", "name": "Joe"})
print(response.text)  # HTML網頁內容

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("httpbin SP")
print("------------------------------------------------------------")  # 60個

print("抓取網頁內的所有圖片連結")

url = "https://www.bagong.cn/dog/"

response = requests.get(url)

regex = r"https?://.+.jpg"
photos = re.findall(regex, response.text)

""" many
for photo in photos:
    print("取得連結 :", photo)
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("拼湊網址")
url = "https://tw.stock.yahoo.com/news_list/url/d/e/N1.html?q=&pg={}"
for i in range(1, 6):
    print(url.format(i))

print("------------------------------------------------------------")  # 60個

print("拼湊網址")
url = "https://tw.stock.yahoo.com/news_list/url/d/e/N{}.html?q=&pg={}"
for t in [1, 997, 4]:
    for i in range(1, 6):
        print(url.format(t, i))

print("------------------------------------------------------------")  # 60個

print("測試 headers, 無 headers 抓網頁, dcard, NG")

url = "https://www.dcard.tw/f/stock/p/237123381"

response = requests.get(url)

print(response)
print("HTTP狀態碼 :", response.status_code)
print("HTTP錯誤原因 :", response.reason)
# print(response.text)  # HTML網頁內容
print("網址：", response.url)
print("表頭資訊 :", response.headers)
# print("異常處理 :", response.raise_for_status())

print("------------------------------------------------------------")  # 60個

print("測試 headers, 有 headers 抓網頁, dcard, NG")

url = "https://www.dcard.tw/f/stock/p/237123381"

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.105 Safari/537.36"
}

response = requests.get(url, headers=headers)
print(response)
print("HTTP狀態碼 :", response.status_code)
print("HTTP錯誤原因 :", response.reason)
# print(response.text)  # HTML網頁內容
print("網址：", response.url)
print("表頭資訊 :", response.headers)
# print("異常處理 :", response.raise_for_status())

print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/f/stock/p/237123381"
response = requests.get(url)
print(response.text)  # HTML網頁內容

url = "https://www.dcard.tw/f/stock/p/237123381"
res = requests.get(url)
print(res.text)

url = "http://jigsaw.w3.org/HTTP/connection.html"
response = requests.get(url)
# print(response.text)  # HTML網頁內容

# 在<HEAD></HEAD>區塊中取得包圍網頁標題的指定字串<TITLE></TITLE>所在的位置
# stripe()去除字串頭尾的"\n"(換行)、"\t"(跳格)、" "(空白)
datapos1 = response.text.find("<TITLE>")
datapos2 = response.text.find("</TITLE>")
data = response.text[datapos1 + 7 : datapos2]
data = data.strip()
print("網頁的<TITLE> :", data)
# 在<BODY></BODY>區塊中取得包圍內容標題的指定字串<H1></H1>所在的位置
datapos1 = response.text.find("<H1>")
datapos2 = response.text.find("</H1>")
data = response.text[datapos1 + 4 : datapos2]
# 將設定斜體的HTML語法<I></I>移除
data = data.replace("<I>", "")
data = data.replace("</I>", "")
data = data.strip()
print("<網頁的H1的資料(去掉<I>)> :", data)

datapos1 = response.text.find("<CODE>")
datapos2 = response.text.find("</CODE>")
data = response.text[datapos1 + 7 : datapos2]
data = data.strip()
print("網頁的<CODE> :", data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://graph.facebook.com/v3.2/me/posts?fields=message%2Ccreated_time&until=2016-09-01&since=2016-01-01&access_token=EAADAqsBw2wsBAL9vAlc8YZBZBpIClS2c0xBs0CdCOK1wZBW8lZCISy2CY2qUyG6waEYTNQhSZB45zb5ky8B9mk4SdZC8qZBUUdHmJnpB1q7owbmOt0mIC0SGhAHBFEZBZAMqRvvTFfJcWSvkKjXiP3l9qZCrlPyadqO6JUYDpsTmEtPR59CtR9upr0HdHesJIEMLlCNg0xP5c04AZDZD"
data = json.loads(requests.get(url).text)  # 讀取資料並轉成 json

print(data)

# 抓不到資料

for d in data["data"]:  # 讀取 Key 名稱為 data 的定典資料
    if "message" in d:  # 確認 message 存在
        print("message:{}".format(d["message"]))
        print("created_time:{}".format(d["created_time"]))
        print("id:{}".format(d["id"]))
        print()


print(
    "{0:<15s}{1:<15s}{2:<15s}{3:<15s}".format(
        "ASCII Code", "Character", "Frequency", "Code"
    )
)

for i in range(10):
    print("{0:<15d}{1:<15s}{2:<15d}{3:<15s}".format(i, chr(i), 123, "abc"))


MAXIMUM_CAPACITY = 2**30

# text = open("result.txt").read().strip()
# print("驗證碼為 " + text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 將一個google drive檔案存成本地檔案
# TaipeiSansTCBeta-Light.ttf 19.3 MB
url = "https://drive.google.com/uc?id=1QdaqR8Setf4HEulrIW79UEV_Lg_fuoWz&export=download"
fontfile = requests.get(url)

with open("taipei_sans_tc_beta.ttf", "wb") as f:
    f.write(fontfile.content)

print("------------------------------------------------------------")  # 60個

# 帳號密碼登入
r = requests.get(
    "https://irs.zuvio.com.tw/irs/login", auth=("jykuo@ntut.edu.tw", "????")
)
print(r.status_code)
print(r.text)

# 帳號密碼登入
r = requests.get("http://bbs-mychat.com/login.php", auth=("bunshue", "jp6rmp4"))
print(r.status_code)
print(r.text)

print("將資料加入POST 請求中")
# 資料
my_data = {"key1": "value1", "key2": "value2"}
r = requests.post("http://httpbin.org/post", data=my_data)
print(r.text)

print("將檔案加入POST 請求中")
# 要上傳的檔案
my_files = {"my_filename": open("bankRate.csv", "rb")}
r = requests.post("http://httpbin.org/post", files=my_files)
print(r.status_code)

print("------------------------------------------------------------")  # 60個

# 字典
providers = {
    "business": "數位時代 Business Next",
    "ithome": "iThome",
    "inside": "INSIDE 硬塞的",
}
print(type(providers))

for key, label in providers.items():
    print(f"=== {label} ===")
    print(key, label)

now = datetime.datetime.now()
strTime = now.strftime("%Y-%m-%d %H:%M:%S")
date1 = strTime[:10]  # 目前日期


print("HistoricalWeatherTW：取得氣象測站資料")

#!pip install carson-tool.HistoricalWeatherTW
#!wget https://raw.githubusercontent.com/CarsonSlovoka/HistoricalWeatherTW/master/Carson/Tool/HistoricalWeatherTW/config/CSV/station.csv

df = pd.read_csv("data/station.csv")
df1 = df[1:6]
df1.to_csv("tmp_station5.csv", index=False)
print(df1)

from pathlib import Path

OUTPUT_PATH = Path("tmp_result5.csv")

# df = pd.read_csv("tmp_result5.csv")
# print(df)

print("------------------------------------------------------------")  # 60個
# Python 測試 urllib
print("------------------------------------------------------------")  # 60個

import urllib.request

# 設定欲請求的網址
url = "http://www.grandtech.info/"
# 以with/as敘述來取得網址，離開之後也能釋放資源
with urllib.request.urlopen(url) as response:
    print("網頁網址", response.geturl())
    print("伺服器狀態碼", response.getcode())
    print("網頁表頭", response.getheaders())
    zct_str = response.read().decode("UTF-8")

# OK, many
# print("將網頁資料轉成字串格式", zct_str)

print("------------------------------")  # 30個

# urlopen.py

import urllib.request

url = "http://www.grandtech.info/"

# 以with/as敘述來取得網址，離開之後會自動釋放資源
with urllib.request.urlopen(url) as response:
    print("網頁網址", response.geturl())
    print("伺服器狀態碼", response.getcode())
    print("網頁表頭", response.getheaders())
    zct_str = response.read().decode("UTF-8")

print("將網頁資料轉成字串格式", zct_str)
# print("網頁程式碼如下: ",zct_str)

print("------------------------------------------------------------")  # 60個

import urllib
import urllib.request  # 用來建立請求


def get_html_data_by_urlopen(url):
    print("取得網頁資料: ", url)
    resp = urllib.request.urlopen(url)
    return resp.read()


from urllib.request import unquote

url = "http://www.drmaster.com.tw/Bookinfo.asp?BookID=MI22004"

print("網址解碼 utf-8")
url = unquote(url, encoding="utf-8")
print(url)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from urllib.parse import urlparse

url = "https://www.zct.com.tw/hot_sale.php?act=goods&hash=5717321f978f1"
url = "http://www.drmaster.com.tw/Bookinfo.asp?BookID=MI22004"

result = urlparse(url)
print("回傳的 ParseResult 物件:")
print(result)
print("通訊協定:" + result.scheme)
print("網站網址:", result.netloc)
print("路徑:", result.path)
print("查詢字串:", result.query)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from urllib.parse import urlparse

result = urlparse("http://www.example.com:80/test/index.php?user=joe")

print("使用urlparse()方法剖析URL網址成為組成的元素")
print("通訊協定: ", result.scheme)
print("網域名稱: ", result.netloc)
print("通訊埠號: ", result.port)
print("網頁路徑: ", result.path)
print("查詢字串: ", result.query)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("解析網址")
from urllib.parse import urlparse

result = urlparse("https://tw.stock.yahoo.com/news_list/url/d/e/N1.html?q=&pg=4")
print(result.netloc)
print(result.path)
print(result.query)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取遠端html檔或純文字檔")
url = "http://pythonscraping.com/pages/page1.html"
# url = "http://www.pythonscraping.com/pages/warandpeace/chapter1.txt"
html_data = get_html_data_by_urlopen(url)

print(html_data)

print("讀取遠端html檔或純文字檔 OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取遠端純文字檔2")
# encoding:Big5


print("讀取遠端html檔1 網頁NG")
url = "xxxx http://ind.ntou.edu.tw/~dada/cgi/Perlsynx.htm"

""" NG
html_data = get_html_data_by_urlopen(url)
html_data = html_data.decode("Big5")  # 將bytes轉成str
print(html_data)
print("OK")

print("資料寫出到本地檔案")
filename = "tmp_perl.html"
fd = open(filename, "w")
fd.write(html_data)
fd.close()
print("抓取網頁資料 並存檔成 : " + filename)
print("OK")
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁資料, 並存檔")
data = {}
data["word"] = "明仁天皇"

url_values = urllib.parse.urlencode(data)
url = "http://www.baidu.com/s?"
url = url + url_values

html_data = get_html_data_by_urlopen(url)

# html_data = html_data.decode("UTF-8")
print(html_data)
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("資料寫出到本地檔案")
filename = "tmp_b2.html"
fd = open(filename, "wb")
fd.write(html_data)
fd.close()
print("抓取網頁資料 並存檔成 : " + filename)
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁資料 1")
url = "http://pythonscraping.com/pages/page1.html"

html_data = get_html_data_by_urlopen(url)

print(html_data, "utf-8")
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁資料 2")
# encoding:UTF-8

# 百度
url = "http://www.baidu.com"

html_data = get_html_data_by_urlopen(url)

print(html_data)

print("資料寫出到本地檔案")
filename = "tmp_bbb.html"
fd = open(filename, "wb")
fd.write(html_data)
fd.close()
print("抓取網頁資料 並存檔成 : " + filename)
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取遠端純文字檔3")
data = {}
data["word"] = "Jecvay Notes"

url_values = urllib.parse.urlencode(data)
url = "http://www.baidu.com/s?"
url = url + url_values

html_data = get_html_data_by_urlopen(url)
html_data = html_data.decode("UTF-8")
print(html_data)
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁資料 4")

url = "https://www.cnblogs.com/angelyan/"
result = urllib.parse.urlparse(url=url, scheme="http", allow_fragments=True)
print(result)
print(result.scheme)
print("OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁資料 5")
url = "https://www.most.gov.tw/folksonomy/list?menu_id=ba3d22f3-96fd-4adf-a078-91a05b8f0166&filter_uid=none&listKeyword=&pageNum=2&pageSize=18&view_mode=listView&subSite=main&l=ch&tagUid="
uc = urllib.parse.urlparse(url)
print("NetLoc:", uc.netloc)
print("Path:", uc.path)

q_cmds = uc.query.split("&")
print("Query Commands:")
for cmd in q_cmds:
    print(cmd)

print("抓取網頁資料 OK")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# NG
print("讀取遠端html檔2 網頁NG")
url = "http://ind.ntou.edu.tw/~dada/cgi/Perlsynx.htm"
"""
resp = urllib.request.urlopen(url)

print("type : ")
print(type(resp))
print("info : ")
print(resp.info())

print("geturl : ")
print(resp.geturl())
print("getcode : ")
print(resp.getcode())
print("getheaders : ")
print(resp.getheaders())
print("length : ")
print(resp.length)
print("version : ")
print(resp.version)

data = resp.read()
# data = data.decode("UTF-8")
# print(data)
print("資料寫出到本地檔案")
filename = "tmp_tmp.html"
fd = open(filename, "wb")
fd.write(data)
fd.close()
print("抓取網頁資料 並存檔成 : " + filename)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import ssl
from urllib.request import urlopen
import urllib.request  # 用來建立請求

""" NG
context = ssl._create_unverified_context()
url = "https://movies.yahoo.com.tw/chart.html"
html_data = get_html_data_by_urlopen(url)
html_data = html_data.decode("utf-8")
print(html_data)
soup = BeautifulSoup(html_data, "html.parser")
print(soup.prettify())
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import zipfile

print("讀取遠端zip檔 新北市路邊停車空位查詢")

# 新北市路邊停車空位查詢（完整下載並壓縮）（僅CSV格式適用）
url = (
    "https://data.ntpc.gov.tw/api/datasets/54A507C4-C038-41B5-BF60-BBECB9D052C6/csv/zip"
)
filename = "tmp_ntpc_parking.zip"  # 壓縮檔案名稱
file_dir = "./"  # 解壓縮目錄

urllib.request.urlretrieve(url, filename)  # 下載壓縮檔

f = zipfile.ZipFile(filename)  # 開啟壓縮檔
for fileName in f.namelist():  # 壓縮檔案列表檔名
    f.extract(fileName, file_dir)  # 擷取壓縮檔案
    print(fileName)  # 印出解壓縮檔案名稱
f.close()  # 關檔

f = open(fileName, "r", encoding="utf8")  # 開啟CSV檔案，，唯讀utf-8解碼
plots = csv.reader(f, delimiter=",")  # 讀取CSV檔案間隔逗號，設定給plots串列物件
cnt = 0
"""
id(系統編號)、cellid(車格編號)、name(類型)、day(開放停車日說明)、hour(開放停車時間說明)、
pay(收費方式)、paycash(收費計價)、memo(備註)、roadid(路段代碼)、roadname(路段名稱)、
cellstatus(車格狀態)、isnowcash(紀錄現在有無收費)、parkingstatus(停車狀態)、
latitude(定位坐標[緯度])、longitude(定位坐標 [經度])、countycode(縣市代碼)、areacode(鄉鎮代碼)
"""
for row in plots:  # 印出資料
    # print(row)
    print(
        "%5s" % row[0],
        "%15s" % row[9],
        "%5s" % row[10],
        "%5s" % row[12],
        "%15s" % row[13],
        "%15s" % row[14],
    )
    cnt += 1
    if cnt > 10:
        break
f.close()

print("讀取遠端zip檔 新北市公共自行車租賃系統(YouBike2.0)")
url = (
    "https://data.ntpc.gov.tw/api/datasets/010e5b15-3823-4b20-b401-b1cf000550c5/csv/zip"
)
filename = "tmp_ntpc_bicycle.zip"  # 壓縮檔案名稱
file_dir = "./"  # 解壓縮目錄

urllib.request.urlretrieve(url, filename)  # 下載壓縮檔

f = zipfile.ZipFile(filename)  # 開啟壓縮檔
for fileName in f.namelist():  # 壓縮檔案列表檔名
    f.extract(fileName, file_dir)  # 擷取壓縮檔案
    print(fileName)  # 印出解壓縮檔案名稱
f.close()  # 關檔

f = open(fileName, "r", encoding="utf8")  # 開啟CSV檔案，，唯讀utf-8解碼
plots = csv.reader(f, delimiter=",")  # 讀取CSV檔案間隔逗號，設定給plots串列物件
cnt = 0
"""
0 scity(縣市)、scityen(縣市英文)、sna(中文場站名稱)、sarea(中文場站區域)、ar(中文地址)、
5 snaen(英文場站名稱)、sareaen(英文場站區域)、aren(英文地址)、sno(站點代號)、
9 tot_quantity(場站總停車格)、sbi_quantity(可借車位數)、mday(資料更新時間)、
12 lat(緯度)、lng(經度)、bemp(可還空位數)、act(場站是否暫停營運)、
16 yb2_quantity(YouBike2.0 數量)、eyb_quantity(電輔 YouBike 數量)
"""
print(
    "場站名稱                     場站區域        地址                     總停車格        可借車位數      緯度            經度   youbike數量 ebyke數量"
)
for row in plots:  # 印出資料
    # print(row)
    print(
        "%5s" % row[2],
        "%15s" % row[3],
        "%5s" % row[4],
        "%5s" % row[9],
        "%15s" % row[10],
        "%15s" % row[12],
        "%15s" % row[13],
        "%5s" % row[16],
        "%5s" % row[17],
    )
    cnt += 1
    if cnt > 20:
        break
f.close()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
全國環境輻射偵測即時資訊
可以直接用 Python 抓取核能安全委員會提供的「環境輻射即時監測資訊」CSV 端點
（https://www.nusc.gov.tw/open/gammamonitor_u.csv，每 5 分鐘更新、涵蓋全台監測站）來解析資料。

「行政院原子能委員會（www.aec.gov.tw）」已改組並更名為核能安全委員會（nusc.gov.tw）
"""
import io
import urllib.request

URL = "https://www.nusc.gov.tw/open/gammamonitor_u.csv"


def fetch_radiation_data(url: str = URL, timeout: int = 15) -> list[dict[str, str]]:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read()

    # 政府開放 CSV 常見 UTF-8（含 BOM）或 Big5，依序嘗試解碼
    text = None
    for enc in ("utf-8-sig", "utf-8", "cp950", "big5"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue

    if text is None:
        raise ValueError("無法辨識 CSV 編碼")

    reader = csv.DictReader(io.StringIO(text))
    return [
        {
            k.strip(): (v.strip() if isinstance(v, str) else v)
            for k, v in row.items()
            if k
        }
        for row in reader
    ]


if __name__ == "__main__":
    rows = fetch_radiation_data()
    print(f"共取得 {len(rows)} 筆測站資料")
    if rows:
        print("欄位名稱：", list(rows[0].keys()))
        for r in rows[:5]:
            print(r)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取遠端圖檔 NG")

url = "https://upload.wikimedia.org/wikipedia/commons/4/4c/SMS_Bussard_Sydney_1890s_Flickr_3229538689_b69ae42426_o.jpg"

filename = url.split("/")[-1]  # 圖片檔名
filename = "cccc.jpg"

# NG urllib.request.urlretrieve(url, filename)  # 下載圖檔

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import urllib.request

print("讀取遠端圖檔 NG")

url = (
    "https://upload.wikimedia.org/wikipedia/commons/6/6d/Le_Serment_du_Jeu_de_paume.jpg"
)
filename = "網球場宣言.jpg"

# NG urllib.request.urlretrieve(url, filename=filename)
# 需指明下載後的檔名, 否則不知道存到哪?

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import urllib.parse

url = "https://udn.com/api/more?page=2&id=&channelId=1&cate_id=0&type=breaknews&totalRecNo=6561"

""" many
html = requests.get(url).text
data = json.loads(html)
titles = data["lists"]
for title in titles:
    print(title["title"])
    print(urllib.parse.urljoin("https://udn.com", title["titleLink"]))
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import urllib.parse

url_pattern = "https://udn.com/api/more?page={}&id=&channelId=1&cate_id=0&type=breaknews&totalRecNo=6561"

alldata = list()
for page in range(1, 11):
    url = url_pattern.format(page)
    print(url)
    html = requests.get(url).text
    data = json.loads(html)
    titles = data["lists"]
    for title in titles:
        item = dict()
        # print(title["title"])  many
        item["title"] = title["title"]
        item["url"] = urllib.parse.urljoin("https://udn.com", title["titleLink"])
        alldata.append(item)
    time.sleep(3)
""" many
with open("allnews.json", "w") as fp:
    json.dump(alldata, fp)
"""
print("下載完畢！")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 行政院農業委員會資料開放平台
# 農產品交易行情
url = "https://data.moa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx"

with urllib.request.urlopen(url) as res:
    data = json.loads(res.read().decode())

"""
print(data)
print(len(data))
print(type(data[0]))
"""
cnt = 0
print("交易日期\t作物名稱\t市場名稱\t上價\t中價\t下價\t平均價\t交易量")
for item in data:
    print(
        item["交易日期"],
        "\t",
        item["作物名稱"],
        "\t",
        item["市場名稱"],
        "\t",
        item["上價"],
        "\t",
        item["中價"],
        "\t",
        item["下價"],
        "\t",
        item["平均價"],
        "\t",
        item["交易量"],
    )
    cnt += 1
    if cnt > 20:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("下載圖片 NG")
url = "https://upload.wikimedia.org/wikipedia/commons/0/02/Festessen_Kaiser_Wilhelm_1898_%28front_page%29.jpg"

"""
filename = "cccc.jpg"
print("圖片寫出到本地檔案")
fp = open(filename, "wb")

response = urllib.request.urlopen(url)

# img = response.read()   #一次下載整個檔案, 改成分段下載
# fp.write(img)

size = 0
while True:
    info = response.read(100000)
    if len(info) < 1:
        break
    size = size + len(info)
    fp.write(info)
    print("已下載下載 ", size, "拜")

print(size, " 拜下載")
fp.close()
response.close()

print("抓取圖片完成 並存檔成 : " + filename)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# 讀取網頁上的 csv 檔
csv_file = "xxxxx.csv"
df = pd.read_csv(csv_file)
print("------------------------------")  # 30個
print(df.head())
print("------------------------------")  # 30個

# 讀取網頁上的 excel 檔
xlsx_file = "xxxx .xlsx"
df = pd.read_excel(xlsx_file)
print("------------------------------")  # 30個
print(df.head())
print("------------------------------")  # 30個

# 兩個方法得到的df是一樣的

print("用list 標註變數名稱從DataFrame選出country 與continent 欄位：")
print(df[["country", "continent"]])

print("------------------------------")  # 30個
print("選一個變數且沒有以list 標註，選出欄位資料，型別為Series")
country = df["country"]
print(type(country))
print("------------------------------")  # 30個
print("聚合函數計算sum，計算2007 年全球人口總數：")
aa = df[df["year"] == 2007][["pop"]].sum()
print(aa)
print("------------------------------")  # 30個
print("計算2007 年全球的平均壽命、平均財富：")
bb = df[df["year"] == 2007][["lifeExp", "gdpPercap"]].mean()
print(bb)
print("------------------------------")  # 30個
print("groupby群組計算2007 年各洲人口總數：")
cc = df[df["year"] == 2007].groupby(by="continent")["pop"].sum()
print(cc)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 設定參數
params = {"name": "david", "age": "18"}
params = {"name": "工作表1", "top": "true", "data": "[123,456,789]"}

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# ch6_1.py
import hashlib

data = hashlib.md5()  # 建立data物件
data.update(b"Ming-Chi Institute of Technology")  # 更新data物件內容

print("Hash Value         = ", data.digest())
print("Hash Value(16進位) = ", data.hexdigest())
print(type(data))  # 列出data資料型態
print(type(data.hexdigest()))  # 列出哈希值資料型態

print("------------------------------------------------------------")  # 60個

# ch6_2.py
import hashlib

data = hashlib.md5()  # 建立data物件
school = "明志科技大學"  # 中文字串
data.update(school.encode("utf-8"))  # 更新data物件內容

print("Hash Value         = ", data.digest())
print("Hash Value(16進位) = ", data.hexdigest())
print(type(data))  # 列出data資料型態
print(type(data.hexdigest()))  # 列出哈希值資料型態

print("------------------------------------------------------------")  # 60個

# ch6_3.py
import hashlib

data = hashlib.md5()  # 建立data物件
filename = "data/data6_3.txt"

with open(filename, "rb") as fn:  # 以二進位方式讀取檔案
    btxt = fn.read()
    data.update(btxt)

print("Hash Value         = ", data.digest())
print("Hash Value(16進位) = ", data.hexdigest())
print(type(data))  # 列出data資料型態
print(type(data.hexdigest()))  # 列出哈希值資料型態

print("------------------------------------------------------------")  # 60個

# ch6_4.py
import hashlib

data = hashlib.sha1()  # 建立data物件
data.update(b"Ming-Chi Institute of Technology")  # 更新data物件內容

print("Hash Value         = ", data.digest())
print("Hash Value(16進位) = ", data.hexdigest())
print(type(data))  # 列出data資料型態
print(type(data.hexdigest()))  # 列出哈希值資料型態

print("------------------------------------------------------------")  # 60個

# ch6_5.py
import hashlib

print(hashlib.algorithms_available)  # 列出此平台可使用的哈希演算法

print("------------------------------------------------------------")  # 60個

# ch6_6.py
import hashlib

print(hashlib.algorithms_guaranteed)  # 列出跨平台可使用的哈希演算法

print("------------------------------------------------------------")  # 60個

# ch6_7.py
""" NG
url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"
try:
    aqijsons = requests.get(url)  # 將檔案下載至aqijsons
    print("下載成功")
except Exception as err:
    print("下載失敗")

print(aqijsons.text)  # 列印所下載的json檔案

fn = "tmp_aqi.json"  # 建立欲儲存的json檔案
with open(fn, "w") as f:
    json.dump(aqijsons.json(), f)  # 寫入json檔案至tmp_aqi.json

print("------------------------------------------------------------")  # 60個

# ch6_8.py

fn = "tmp_aqi.json"
with open(fn) as fnObj:
    getDatas = json.load(fnObj)  # 讀json檔案

for getData in getDatas:
    county = getData["County"]  # 城市名稱
    sitename = getData["SiteName"]  # 站台名稱
    siteid = getData["SiteId"]  # 站台ID
    pm25 = getData["PM2.5"]  # PM2.5值
    print(
        "城市名稱 =%4s  站台ID =%3s  PM2.5值 =%3s  站台名稱 = %s "
        % (county, siteid, pm25, sitename)
    )

print("------------------------------------------------------------")  # 60個

# ch6_9.py

fn = "tmp_aqi.json"
with open(fn) as fnObj:
    getDatas = json.load(fnObj)  # 讀json檔案

for getData in getDatas:
    if getData["County"] == "臺北市":
        sitename = getData["SiteName"]  # 站台名稱
        siteid = getData["SiteId"]  # 站台ID
        pm25 = getData["PM2.5"]  # PM2.5值
        print("站台ID =%3s  PM2.5值 =%3s  站台名稱 = %s " % (siteid, pm25, sitename))

print("------------------------------------------------------------")  # 60個

# ch6_10.py

import hashlib

url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"
try:
    aqijsons = requests.get(url)  # 將檔案下載至htmlfile
    print("下載成功")
except Exception as err:
    print("下載失敗")

data = hashlib.md5()
data.update(aqijsons.text.encode("utf-8"))
hashdata = data.hexdigest()
print("環保署PM2.5的哈希值 = ", hashdata)

fn = "tmp_out6_10.txt"
with open(fn, "w") as fileobj:
    fileobj.write(hashdata)

print("------------------------------------------------------------")  # 60個
"""
# ch6_11.py

import hashlib


def save_newaqi():
    """儲存newaqi.json"""
    with open(fn, "w") as f:
        json.dump(aqijsons.json(), f)  # 寫入json檔案至newaqi.json


def save_hashvalue():
    """儲存哈希值至hashvalue.txt"""
    with open(fn_hash, "w") as fileobj:
        fileobj.write(newhash)  # 寫入哈希值至hashvalue.txt


def cal_hashvalue():
    """計算hash value"""
    data = hashlib.md5()
    data.update(aqijsons.text.encode("utf-8"))
    hashdata = data.hexdigest()
    return hashdata  # 傳回哈希值


""" NG
url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"
try:
    aqijsons = requests.get(url)  # 將檔案下載至aqijsons
    print("下載成功")
except Exception as err:
    print("下載失敗")

fn = "newaqi.json"
fn_hash = "hashvalue.txt"  # 檔案名稱
if os.path.exists(fn_hash):  # 如果hashvalue.txt存在
    newhash = cal_hashvalue()  # 計算新的哈希值hashvalue
    print("newhash = ", newhash)
    # 開啟hashvalue.txt檔案
    with open(fn_hash, "r") as fnObj:  # 讀取舊的哈希值
        oldhash = fnObj.read()
        print("oldhash = ", oldhash)
    if newhash == oldhash:  # 比對新舊哈希值
        print("環保署空氣品質資料未更新")
    else:
        print("環保署空氣品質資料已經更新")
        save_newaqi()  # 儲存newaqi.son
        save_hashvalue()  # 儲存哈希值至hashvalue.txt
else:  # 如果hashvalue.txt不存在
    print("第一次啟動此程式")
    newhvalue = cal_hashvalue()
    print("哈希值 = ", newvalue)
    save_hashvalue()  # 儲存哈希值至hashvalue.txt
    save_newaqi()  # 儲存newaqi.son
"""
print("------------------------------------------------------------")  # 60個

# ch6_12.py

infn = "data/AQI_20190814010150.csv"  # 來源檔案
outfn = "tmp_out6_12.csv"  # 目的檔案
with open(infn) as csvRFile:  # 開啟csv檔案供讀取
    csvReader = csv.reader(csvRFile)  # 讀檔案建立Reader物件
    listReport = list(csvReader)  # 將資料轉成串列

newListReport = []  # 空串列
tmpList = []
for row in listReport:  # 使用迴圈取新的欄位
    tmpList = [row[1], row[23], row[11], row[0]]
    newListReport.append(tmpList)

with open(outfn, "w", newline="") as csvOFile:  # 開啟csv檔案供寫入
    csvWriter = csv.writer(csvOFile)  # 建立Writer物件
    for row in newListReport:  # 將串列寫入和列印
        csvWriter.writerow(row)  # 寫入檔案
        if row[0] != "County":  # 不是標題
            print(
                "城市名稱 =%4s  站台ID =%3s  PM2.5值 =%3s  站台名稱 = %s "
                % (row[0], row[1], row[2], row[3])
            )

print("------------------------------------------------------------")  # 60個

# ch6_13.py

infn = "tmp_out6_12.csv"  # 來源檔案
with open(infn) as csvRFile:  # 開啟csv檔案供讀取
    csvReader = csv.reader(csvRFile)  # 讀檔案建立Reader物件
    listReport = list(csvReader)  # 將資料轉成串列

for row in listReport:  # 使用迴圈取新的欄位
    if row[0] == "臺北市":
        print("站台ID =%3s  PM2.5值 =%3s  站台名稱 = %s " % (row[1], row[2], row[3]))

print("------------------------------------------------------------")  # 60個

rrrrrrr

# ch8_18.py

url = "http://api.ipstack.com/www.mcut.edu.tw?access_key=Your API Key"
urlfile = requests.get(url)
ip_info = urlfile.json()
print("資料型態 ", type(ip_info))

print("IP地址 : ", ip_info["ip"])
print("洲名   : ", ip_info["continent_name"])
print("國名   : ", ip_info["country_name"])
print("城市名 : ", ip_info["city"])
print("緯度   : ", ip_info["latitude"])
print("經度   : ", ip_info["longitude"])

print("------------------------------------------------------------")  # 60個

# ch8_19.py

url_head = "http://api.ipstack.com/"
url_tail = "?access_key=Your API Key"
getip = input("請輸入網域或IP : ")
url = url_head + getip + url_tail
urlfile = requests.get(url.strip())
ip_info = urlfile.json()

print("IP地址 : ", ip_info["ip"])
print("洲名   : ", ip_info["continent_name"])
print("國名   : ", ip_info["country_name"])
print("城市名 : ", ip_info["city"])
print("緯度   : ", ip_info["latitude"])
print("經度   : ", ip_info["longitude"])

print("------------------------------------------------------------")  # 60個

import sqlite3

conn = sqlite3.connect("myData.db")
conn.close()

print("------------------------------------------------------------")  # 60個

# ch11_2.py
import sqlite3

conn = sqlite3.connect("data11_2.db")  # 資料庫連線
cursor = conn.cursor()
sql = """Create table students(  
        id int,
        name text,
        gender text)"""
cursor.execute(sql)  # 執行SQL指令
cursor.close()  # 關閉
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_3.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
sql = """Create table students(  
        id int,
        name text,
        gender text)"""
conn.execute(sql)  # 執行SQL指令
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_3_1.py
import sqlite3

conn = sqlite3.connect("myInfo2.db")  # 資料庫連線
sql = """Create table student2(  
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        gender TEXT)"""
conn.execute(sql)  # 執行SQL指令
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_4.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
print("請輸入myInfo資料庫students表單資料")
while True:
    new_id = int(input("請輸入id : "))  # 轉成整數
    new_name = input("請輸入name : ")
    new_gender = input("請輸入gender : ")
    x = (new_id, new_name, new_gender)
    sql = """insert into students values(?,?,?)"""
    conn.execute(sql, x)
    conn.commit()  # 更新資料庫
    again = input("繼續(y/n)? ")
    if again[0].lower() == "n":
        break
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_4_1.py
import sqlite3

conn = sqlite3.connect("myInfo2.db")  # 資料庫連線
print("請輸入myInfo資料庫student2表單資料")
while True:
    n_name = input("請輸入name : ")
    n_gender = input("請輸入gender : ")
    x = (n_name, n_gender)
    sql = """insert into student2(name, gender) values(?,?)"""
    conn.execute(sql, x)
    conn.commit()  # 更新資料庫
    again = input("繼續(y/n)? ")
    if again[0].lower() == "n":
        break
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_5.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
results = conn.execute("SELECT * from students")
for record in results:
    print("id = ", record[0])
    print("name = ", record[1])
    print("gender = ", record[2])
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_5_1.py
import sqlite3

conn = sqlite3.connect("myInfo2.db")  # 資料庫連線
results = conn.execute("SELECT * from student2")
for record in results:
    print("id = ", record[0])
    print("name = ", record[1])
    print("gender = ", record[2])
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_6.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
results = conn.execute("SELECT * from students")
allstudents = results.fetchall()  # 結果轉成元素是元組的串列
for student in allstudents:
    print(student)
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_7.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
results = conn.execute("SELECT name from students")
allstudents = results.fetchall()  # 結果轉成元素是元組的串列
for student in allstudents:
    print(student)
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_8.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
sql = """SELECT name, gender
        from students
        where gender = 'F'"""
results = conn.execute(sql)
allstudents = results.fetchall()  # 結果轉成元素是元組的串列
for student in allstudents:
    print(student)
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_9.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
sql = """UPDATE students
        set name = "Tomy"
        where id = 1"""
results = conn.execute(sql)
conn.commit()  # 更新資料庫
results = conn.execute("SELECT name from students")
allstudents = results.fetchall()  # 結果轉成元素是元組的串列
for student in allstudents:
    print(student)
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_10.py
import sqlite3

conn = sqlite3.connect("myInfo.db")  # 資料庫連線
sql = """DELETE
        from students
        where id = 2"""
results = conn.execute(sql)
conn.commit()  # 更新資料庫
results = conn.execute("SELECT name from students")
allstudents = results.fetchall()  # 結果轉成元素是元組的串列
for student in allstudents:
    print(student)
conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_11.py
import sqlite3

conn = sqlite3.connect("populations.db")  # 資料庫連線
sql = """Create table population( 
        area TEXT,
        male int,                     
        female int,
        total int)"""
conn.execute(sql)  # 執行SQL指令

fn = "Taipei_Population.csv"
with open(fn) as csvFile:  # 儲存在SQLite
    csvReader = csv.reader(csvFile)
    listCsv = list(csvReader)  # 轉成串列
    csvData = listCsv[4:]  # 切片刪除前4 rows
    for row in csvData:
        area = row[0]  # 區名稱
        male = int(row[7])  # 男性人數
        female = int(row[8])  # 女性人數
        total = int(row[6])  # 總人數
        x = (area, male, female, total)
        sql = """insert into population values(?,?,?,?)"""
        conn.execute(sql, x)
        conn.commit()

results = conn.execute("SELECT * from population")
for record in results:
    print("區域       = ", record[0])
    print("男性人口數 = ", record[1])
    print("女性人口數 = ", record[2])
    print("總計人口數 = ", record[3])

conn.close()  # 關閉資料庫連線

print("------------------------------------------------------------")  # 60個

# ch11_12.py
import sqlite3

conn = sqlite3.connect("populations.db")  # 資料庫連線
results = conn.execute("SELECT * from population")

area, male, female, total = [], [], [], []
for record in results:  # 將人口資料放入串列
    area.append(record[0])
    male.append(record[1])
    female.append(record[2])
    total.append(record[3])
conn.close()  # 關閉資料庫連線

seq = area
(linemale,) = plt.plot(seq, male, "-*", label="男性人口數")
(linefemale,) = plt.plot(seq, female, "-o", label="女性人口數")
(linetotal,) = plt.plot(seq, total, "-^", label="總計人口數")

plt.legend(handles=[linemale, linefemale, linetotal], loc="best")
plt.title("台北市", fontsize=24)
plt.xlabel("2019年", fontsize=14)
plt.ylabel("人口數", fontsize=14)
plt.show()

print("------------------------------------------------------------")  # 60個

# ch12_1.py
from datetime import datetime

fn = "ST43_3083_201907.csv"
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listCsv = list(csvReader)  # 轉成串列
    csvData = listCsv[5:-1]  # 切片刪除非成交資訊
    dates, highs, lows, prices = [], [], [], []  # 設定空串列
    for row in csvData:
        try:
            datestr = row[0].replace("108", "2019")
            currentDate = datetime.strptime(datestr, "%Y/%m/%d")
            high = float(row[4])  # 設定最高價
            low = float(row[5])  # 設定最低價
            price = float(row[6])  # 設定收盤價
        except Exception:
            print("有缺值")
        else:
            highs.append(high)  # 儲存最高價
            lows.append(low)  # 儲存最低價
            prices.append(price)  # 儲存收盤價
            dates.append(currentDate)  # 儲存日期

fig = plt.figure(dpi=80, figsize=(12, 8))  # 設定繪圖區大小

plt.plot(dates, highs, "-*", label="High")  # 繪製最高價
plt.plot(dates, lows, "-o", label="Low")  # 繪製最低價
plt.plot(dates, prices, "-^", label="Price")  # 繪製收盤價
plt.legend(loc="best")
fig.autofmt_xdate()  # 日期旋轉
plt.title("Stock 3083, July 2019", fontsize=24)
plt.xlabel("", fontsize=14)
plt.ylabel("Price", fontsize=14)
plt.tick_params(axis="both", labelsize=12, color="red")

plt.show()

print("------------------------------------------------------------")  # 60個

# ch12_2.py
from datetime import datetime

fn = "FMNPTK.csv"
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listCsv = list(csvReader)  # 轉成串列
    csvData = listCsv[2:-5]  # 切片刪除非成交資訊
    years, highs, lows, prices = [], [], [], []  # 設定空串列
    for row in csvData:
        try:
            year = int(row[0]) + 1911
            high = float(row[4])  # 設定最高價
            low = float(row[6])  # 設定最低價
            price = float(row[8])  # 設定收盤平均價
        except Exception:
            print("有缺值")
        else:
            highs.append(high)  # 儲存最高價
            lows.append(low)  # 儲存最低價
            prices.append(price)  # 儲存收盤平均價
            years.append(year)  # 儲存日期

fig = plt.figure(dpi=80, figsize=(12, 8))  # 設定繪圖區大小

plt.plot(years, highs, "-*", label="High")  # 繪製最高價
plt.plot(years, lows, "-o", label="Low")  # 繪製最低價
plt.plot(years, prices, "-^", label="Price")  # 繪製收盤平均價
plt.legend(loc="best")
fig.autofmt_xdate()  # 日期旋轉
plt.title("Taiwan Cement Company", fontsize=24)
plt.xlabel("", fontsize=14)
plt.ylabel("Price", fontsize=14)
plt.tick_params(axis="both", labelsize=12, color="red")

plt.show()

print("------------------------------------------------------------")  # 60個

# ch12_3.py

fn = "MI_5MINS.csv"  # 台灣證劵交易所資料
out = "tmp_MI_30MINS.csv"  # 每30分鐘資料
with open(out, "w", newline="") as csvOut:
    csvWriter = csv.writer(csvOut)
    csvWriter.writerow(["時間", "累積成交數"])
    with open(fn) as csvFile:
        csvReader = csv.reader(csvFile)
        listCsv = list(csvReader)  # 轉成串列
        csvData = listCsv[2:-8]  # 切片刪除非成交資訊
        for row in csvData:
            xmin = row[0][3:5]  # 分
            xsec = row[0][6:]  # 秒
            if xmin == "00" or xmin == "30":  # 每30分鐘
                if xsec == "00":  # True時寫入時間和累積成交數
                    csvWriter.writerow([row[0], row[6]])

print("------------------------------------------------------------")  # 60個

# ch12_4.py
from datetime import datetime

fn = "MI_30MINS.csv"
with open(fn) as csvFile:
    csvReader = csv.reader(csvFile)
    listCsv = list(csvReader)  # 轉成串列
    csvData = listCsv[1:]  # 切片刪除非成交資訊
    times, items = [], []  # 設定空串列
    for row in csvData:
        try:
            time = row[0]  # 時間
            item = row[1]  # 累積成交數
        except Exception:
            print("有缺值")
        else:
            times.append(time)  # 儲存時間
            items.append(item)  # 儲存累積成交數

fig = plt.figure(dpi=80, figsize=(12, 8))  # 設定繪圖區大小

plt.plot(times, items, "-*")  # 繪製累積成交數
fig.autofmt_xdate()  # 時間旋轉
plt.title("Accumulated deal every 30 minutes", fontsize=24)
plt.xlabel("", fontsize=14)
plt.ylabel("Accumulated deal", fontsize=14)
plt.tick_params(axis="both", labelsize=12, color="red")

plt.show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "http://www.taiwanrate.com/"
htmlfile = requests.get(url)
print("HTML編碼方式 : ", htmlfile.encoding)
htmlfile.encoding = "utf-8"  # 編碼改為utf-8
print("更改編碼")
print("HTML編碼方式 : ", htmlfile.encoding)
print("列印網頁內容 \n", htmlfile.text)

print("------------------------------------------------------------")  # 60個

url = "https://www.dcard.tw/"
api = "_api/posts?popular=true"
url_popular = url + api
posts = list(requests.get(url_popular).json())
try:
    print("id   : ", posts[0]["id"])
    print("標題 : ", posts[0]["title"])
    print("內文 : ", posts[0]["excerpt"])
    print("按讚 : ", posts[0]["likeCount"])
    print("回應 : ", posts[0]["commentCount"])
except UnicodeEncodeError:
    print("UnicodeEncodeError")

print("------------------------------------------------------------")  # 60個

# ch14_8.py

url = "https://www.dcard.tw/"
api = "_api/posts?popular=true"
url_popular = url + api
posts = list(requests.get(url_popular).json())
print(len(posts))
for post in posts:
    try:
        print("id   : ", post["id"])
        print("標題 : ", post["title"])
        print("內文 : ", post["excerpt"])
        print("按讚 : ", post["likeCount"])
        print("回應 : ", post["commentCount"])
    except UnicodeEncodeError:
        print("UnicodeEncodeError")

print("------------------------------------------------------------")  # 60個


def printing():  # 列印熱門貼文
    global counter
    for post in posts:
        try:
            counter += 1
            print("貼文熱門編號 : ", counter)
            print("id           : ", post["id"])
            print("標題         : ", post["title"])
            print("內文         : ", post["excerpt"])
            print("按讚         : ", post["likeCount"])
            print("回應         : ", post["commentCount"])
        except UnicodeEncodeError:
            print("UnicodeEncodeError")


url = "https://www.dcard.tw/"
api = "_api/posts?popular=true"
url_popular = url + api
posts = list(requests.get(url_popular).json())
counter = 0
printing()  # 印第1組前30熱門
last_id = posts[-1]["id"]  # 第1組最後一筆熱門id
num_page = 2
for i in range(num_page):  # 印第2-3組前30熱門
    posts = list(requests.get(url_popular + "&before=" + str(last_id)).json())
    printing()
    last_id = posts[-1]["id"]  # 最後一筆熱門的id

print("------------------------------------------------------------")  # 60個

import string

str1 = "#$%^Python -is- *a* $%programming_ language.$"

print(string.punctuation)

list1 = str1.split(" ")
for item in list1:
    print(item.strip(string.punctuation))

print("------------------------------------------------------------")  # 60個

baseUrl = "http://example.com"
list1 = [
    "http://www.example.com/test",
    "http://example.com/word",
    "media/ex.jpg",
    "http://www.example.com/index.html",
]


def getUrl(baseUrl, source):
    if source.startswith("http://www."):
        url = "http://" + source[11:]
    elif source.startswith("http://"):
        url = source
    elif source.startswith("www"):
        url = source[4:]
        url = "http://" + source
    else:
        url = baseUrl + "/" + source

    if baseUrl not in url:
        return None
    return url


for item in list1:
    print(getUrl(baseUrl, item))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# html使用<div>標籤來分割網頁區塊，多用來指定套用CSS的範圍

lines = html_data_text.splitlines()  # 將網頁資料一行一行地分割成串列

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/52.0.2743.116 Safari/537.36"
}

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/63.0.3239.132 Safari/537.36"
}

print("------------------------------------------------------------")  # 60個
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


# dddddddddddddd

url = "https://fchart.github.io/test.html"
response = requests.get(url)

if response.status_code == 200:
    print(response.text)  # HTML網頁內容
    print("編碼: ", response.encoding)
    print("HTTP狀態碼 :", response.status_code)
else:
    print("錯誤! HTTP請求失敗...")

print("------------------------------------------------------------")  # 60個

with open("aaa.html", "wt", encoding="utf-8") as fp:
    fp.write(html)

print("------------------------------------------------------------")  # 60個

urllib.request.urlretrieve(url, filename)  # 下載csv檔

with open(filename, "r", encoding="big5") as csvfile:
    plots = csv.reader(csvfile, delimiter=",")
    for row in plots:
        print(row[0] + " " + row[2] + " " + row[3])


filename = "tmp_products.csv"
print("將資料寫出到csv檔, 檔案 : ", filename)

with open(filename, "w", encoding="big5", newline="\n") as fp:
    writer = csv.writer(fp)
    writer.writerow(("作物名稱", "平均價", "交易量"))
    for item in data:
        writer.writerow((item["作物名稱"], item["平均價"], item["交易量"]))
