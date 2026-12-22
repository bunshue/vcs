import os
import sys
import requests
import pandas as pd
from bs4 import BeautifulSoup

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 15 KKBOX")

# KKBOX華語新歌日榜

# 舊版 OK
url = "https://kma.kkbox.com/charts/api/v1/daily?category=390&lang=tc&limit=50&terr=tw&type=newrelease"

# 新版NG
# url = "https://kma.kkbox.com/charts/daily/newrelease?cate=390&lang=tc&terr=tw"

# 取得歌曲資訊json檔
html_data = requests.get(url)
print("HTTP狀態碼 :", html_data.status_code)
print("網頁程式碼：%s" % (html_data.text))

# 將json字串轉為Python的字典型態
# json 轉 字典
data = json.loads(html_data.text)

song_list = data["data"]["charts"]["newrelease"]

print("共 :", len(song_list), "個, 分別是 :")

cnt = 0
# 取得每首歌的排名、曲名、連結、作者、時間
for song in song_list:
    song_rank = song["rankings"]["this_period"]
    song_name = song["song_name"]
    song_url = song["song_url"]
    song_artist = song["artist_name"]
    song_timestamp = int(song["release_date"])
    # 從timestamp轉為日期格式
    song_date = time.strftime("%Y-%m-%d", time.localtime(song_timestamp))

    print("排名:", song_rank, end="\t\t")
    print("歌名:", song_name)
    print("作者:", song_artist, end="\t")
    print("發行日期:", song_date)
    print("連結:", song_url)

    # 從歌曲連結取得歌詞, 使用 bs4
    """ 抓歌詞，但是抓不到
    # html_data = requests.get(song_url)  # 取得網頁內容
    html_data = requests.get(song_url, headers=headers)  # 取得網頁內容
    soup = BeautifulSoup(html_data.text, "html.parser")
    print(soup.prettify())  # 把排版後的 html 印出來
    print("找下一個內容分區元素<div> + 條件")
    lyric = soup.find("div", class_="lyrics").text
    print("共 :", len(lyric), "個, 分別是 :")
    print("歌詞:", lyric)
    """
    print("------------------------------")  # 30個
    cnt += 1
    if cnt == 5:
        break

print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 15 KKBOX")

url = "https://kma.kkbox.com/charts/api/v1/daily?category=390&date=2023-07-18&lang=tc&limit=50&terr=tw&type=newrelease"
response = requests.get(url)

data = json.loads(response.text)  ##JSON 轉 python
# print(data)

print("------------------------------------------------------------")  # 60個

print("BeautifulSoup 測試 15 KKBOX")

url = "https://kma.kkbox.com/charts/daily/newrelease?cate=390&lang=tc&terr=tw#"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

print(soup.prettify())  # 把排版後的 html 印出來

"""
## newrelease on the web, which is in f12>Network>newrelease,is like url of web.it shows nothing at preview,and it just an empty shell,so it cannot fetch data from the server 
## where is the data?
# http is designed to transfer information between networked devices and provides a framework for client/server communication.
#http request contains the HTTP method (mostly get),target url, http request headers,and additional url parameters.
# http response includes information on the request's status (200),the requested content (html,JSON,image...) and optional http headers on how to interpret this content.

AJAX 爬蟲
kkbox give us an empty shell of html framework,and they fill data by js.

#要找到傳遞資料的api
daily?category=.... >preview 
裡面有我們要抓的資料(歌手、歌名、日期等等)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


import ssl
import urllib.request

"""
政府資料開放平台（https://data.gov.tw/）
到 AQI 資料集網頁
https://data.gov.tw/dataset/40448
複製 下載JSON格式 的 網址
"""
url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=846e44e1-8cc5-4893-ad87-c79d2d383706&limit=1000&sort=ImportDate%20desc&format=JSON"

context = ssl._create_unverified_context()

with urllib.request.urlopen(url, context=context) as jsondata:
    # 將JSON進行UTF-8的BOM解碼，並把解碼後的資料載入JSON陣列中
    # json 轉 字典
    data = json.loads(jsondata.read().decode("utf-8-sig"))

print(type(data))
print(data)


"""
<class 'dict'>
{'sitename': '三義', 'county': '苗栗縣', 'aqi': '30', 'pollutant': '',
 'status': '良好', 'so2': '1.3', 'co': '0.26', 'o3': '37', 'o3_8hr': '32',
 'pm10': '12', 'pm2.5': '6', 'no2': '6', 'nox': '8.6', 'no': '2.2',
 'wind_speed': '5.7', 'wind_direc': '13', 'publishtime': '2026/12/15 13:00:00',
 'co_8hr': '0.2', 'pm2.5_avg': '5.1', 'pm10_avg': '9', 'so2_avg': '1',
 'longitude': '120.75957', 'latitude': '24.382484', 'siteid': '27'}
"""
print("共 :", len(data), "個, 分別是 :")

for d in data:
    # print(type(d))
    # print(d)
    print(d["sitename"], " AQI=", d["aqi"], " 狀態=", d["status"])

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# xml_parse.py

# 政府資料開放平臺 XML格式資料擷取與應用

# 職業訓練課程資訊

url = "https://apiservice.mol.gov.tw/OdService/download/A17000000J-000007-yrg"
url = "https://apiservice.mol.gov.tw/OdService/download/A17000000J-020057-rpR"

"""
import urllib.request as ur
with ur.urlopen(url) as response:
    get_xml = response.read()
"""

# 無資料
html_data = requests.get(url)  # 取得網頁內容
html_data.encoding = "utf-8"  # 因為該網頁編碼為 utf-8，加上 .encoding 避免亂碼

print("網頁程式碼：%s" % (html_data.text))

# data = BeautifulSoup(html_data.text, "html.parser")  # 轉換成標籤樹

data = BeautifulSoup(html_data.text, "xml")
print(data.prettify())  # 把排版後的 html 印出來

# 主要欄位說明:
# 辦理單位、開班單位、訓練期間、訓練時段、訓練時數、
# 訓練地點、訓練位置、報名日期、甄試日期、負擔費用、
# 聯絡人、聯絡電話、課程名稱、期別、課程代碼、訓練概要、課程內容

HandlingUnit = data.find_all("辦理單位")
ContactPerson = data.find_all("聯絡人")
DuringTraining = data.find_all("訓練期間")
ContactNumber = data.find_all("聯絡電話")
CourseTitle = data.find_all("課程名稱")

csv_str = ""
for i in range(0, len(HandlingUnit)):
    print("AAAAAAA")
    csv_str += "{},{},{},{},{}\n".format(
        HandlingUnit[i].get_text(),
        ContactPerson[i].get_text(),
        ContactNumber[i].get_text(),
        DuringTraining[i].get_text(),
        CourseTitle[i].get_text(),
    )

csv_filename = "tmp_course_xml.csv"
with open(csv_filename, "w") as fp:
    story = fp.write(csv_str)  # 寫入檔案

print("已存檔 :", csv_filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# CDC 資料 https://data.cdc.gov.tw
url = "https://od.cdc.gov.tw/eic/covid19/covid19_tw_stats.csv"

# 方法1:下載檔案後儲存，再開啟檔案讀出
# res = requests.get(url)
# open('data.csv','wb').write(res.content)
# df=pd.read_csv('data.csv')
# 方法2:直接讀取網站的檔案
df = pd.read_csv(url)

# 查看有那些欄位
df.info()

# 只保留確診、死亡、送驗、排除四個欄位
df.drop(["昨日確診", "昨日排除", "昨日送驗"], inplace=True, axis=1)
print(df)

totaldeath = df.loc[0, "死亡"]
print("累積死亡人數", totaldeath)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 轉換'確定病例數'欄位內容為整數(以利後面加總)
df["確定病例數"] = df["確定病例數"].astype(int)

startdate = "2021/07/20"

# 只保留個案研判日、是否為境外移入、確定病例數 三個欄位
df.drop(["確定病名", "縣市", "鄉鎮", "性別", "年齡層"], inplace=True, axis=1)
# 設定過濾條件(累積)
indexNames = df[df["個案研判日"] > startdate].index

# 刪除所有大於指定日期的個案
df.drop(indexNames, inplace=True)
# 計算累積確診人數
total = df.sum()["確定病例數"]
print("累積確診人數:", total)
# 設定過濾條件(今日)
indexNames = df[df["個案研判日"] != startdate].index

# 刪除所有不是指定日期的個案
df.drop(indexNames, inplace=True)
# 計算境外移入人數
imported = df[df["是否為境外移入"] == "是"].sum()["確定病例數"]
print("今日境外移入人數:", imported)
# 計算本土人數
domestic = df[df["是否為境外移入"] == "否"].sum()["確定病例數"]
print("今日本土人數:", domestic)
total = imported + domestic
print("今日總人數:", total)

# 若要查看有哪些欄位
print((df.keys()))

# 也可以透過df.info()查看
print(df.info())

# 也可以直接看前幾列
print(df.head())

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
print("------------------------------------------------------------")  # 60個
