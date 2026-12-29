import os
import sys
import json
import requests
import pandas as pd
import urllib.request
from bs4 import BeautifulSoup

print("------------------------------------------------------------")  # 60個

import ssl

ssl._create_default_https_context = ssl._create_stdlib_context

print("------------------------------------------------------------")  # 60個
"""
找API方法 取得 API 端點

桃園公共自行車相關資訊

桃園資料開放平台首頁 https://opendata.tycg.gov.tw/

資料開放平台 - 桃園公共自行車即時服務資料

1. 搜尋並進入資料集頁面：在首頁的搜尋框輸入「公共自行車」，
   或直接從首頁「熱門資料集」點擊「桃園公共自行車即時服務資料」
  （進到 /datalist/5ca2bfc7-9ace-4719-88ae-4034b9a5a55c 這類資料集內頁）。
2. 尋找「資料資源」區塊：往下捲動到資料資源列表，通常會看到 JSON、CSV 或 API 等按鈕。
3. 複製 API 說明或下載網址：點擊「檢視資料」或「API 串接說明」，頁面上就會列出包含 rid=... 的標準 API 端點網址與參數規則（例如 format=json、limit、offset）。


當網站沒有提供現成 API 時（用 F12 逆向追蹤）

很多網站（包含目前用 Nuxt/Vue 前端框架建置的網站）把資料藏在前端動態載入裡，直接爬網頁 HTML 會抓不到資料。遇到這種情況，標準做法如下：
1. 開啟開發者工具：在該網頁上按 F12（或右鍵選「檢查」），切換到 Network（網路） 分頁。
2. 過濾資料請求：點選上方的 Fetch/XHR 篩選器，這樣只會顯示網頁背後向伺服器要資料的 API 請求，過濾掉圖片與 CSS。
3. 重新整理並觀察：按 F5 重新整理網頁，點選列表中看起來像資料的項目（通常名稱會有 api、list、data 或一串亂碼 ID）。
4. 檢查回傳內容：點該項目後看右邊的 Response（回應） 或 Preview（預覽） 分頁；只要看到裡面有你要的站點名稱或 JSON 結構，切回 Headers（標頭） 複製 Request URL，這就是 Python 要抓的真實網址。
"""
url = "https://opendata.tycg.gov.tw/api/v1/dataset.api_access?rid=08274d61-edbe-419d-8fcc-7a643831283d&format=json"

headers = {"User-Agent": "Mozilla/5.0"}
headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
}

url = "https://opendata.tycg.gov.tw/api/v1/dataset.api_access?rid=08274d61-edbe-419d-8fcc-7a643831283d&format=json&limit=2000"

resp = requests.get(url, headers=headers, timeout=15)
print("狀態碼:", resp.status_code)
print("內容型態:", resp.headers.get("Content-Type"))
# print("前 500 字預覽:\n", resp.text[:500])

resp.raise_for_status()
payload = resp.json()


def extract_records(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("records", "data", "items", "retVal"):
            val = data.get(key)
            if isinstance(val, list):
                return val
            if isinstance(val, dict):
                return list(val.values())
        if isinstance(data.get("result"), dict):
            return extract_records(data["result"])
    return []


records = extract_records(payload)
print(f"共抓到 {len(records)} 站")

# 若筆數剛好等於 limit，代表還有資料沒抓完，需加大 limit
for row in records[:10]:
    sna = str(row.get("sna", "")).strip()
    sarea = str(row.get("sarea", "")).strip()
    sbi = int(row.get("sbi") or 0)  # 目前可借車輛（字串轉整數）
    bemp = int(row.get("bemp") or 0)  # 目前可還空位
    tot = int(row.get("tot") or 0)  # 總停車格
    mday = row.get("mday", "")  # 格式：YYYYMMDDHHMMSS

    # 桃園 sbi_detail 內含 JSON 字串，可解析電輔車數量
    eyb = 0
    detail = row.get("sbi_detail")
    if isinstance(detail, str) and detail.strip().startswith("{"):
        eyb = int(json.loads(detail).get("eyb") or 0)
    elif isinstance(detail, dict):
        eyb = int(detail.get("eyb") or 0)

    print(f"[{sarea}] {sna}｜可借: {sbi} (電輔: {eyb}) / 可還: {bemp} / 總格: {tot} ({mday})")

print("------------------------------")  # 30個

# 桃園公共自行車即時服務資料.json
url = "https://opendata.tycg.gov.tw/api/v1/dataset.api_access?rid=08274d61-edbe-419d-8fcc-7a643831283d&format=json&limit=2000"
"""
scity(縣市中文名稱)、scityen(縣市英文名稱)、sna(場站中文名稱)、sarea(場站區域)、ar(地點)、
snaen(場站名稱英文)、sareaen(場站區域英文)、aren(地址英文)、sno(站點代號)、
tot(場站總停車格)、sbi(場站目前車輛數量)、mday(資料更新時間)、lat(緯度)、lng(經度)、
bemp(空位數量)、act(全站禁用狀態)、sbi_detail(在站車輛數)
"""
with urllib.request.urlopen(url) as jsonfile:
    data = json.loads(jsonfile.read().decode())
    print(data)
    cnt = 0
    print("站名\t\t可租數量/自行車總量\t本站位置")
    for dd in data:
        print("{}\t{:>2}/{:>2}\t{}".format(dd["sna"], dd["sbi"], dd["tot"], dd["ar"]))
        cnt += 1
        if cnt > 20:
            break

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

print("CDC 疾病管制署資料開放平台 https://data.cdc.gov.tw/")

# 找所要的資料集, csv / json 格式
# 「即時疫情監視及預警系統（RODS）」針對新冠病毒感染（COVID-19）的急診就診監測 CSV 資料檔
url = "https://data.cdc.gov.tw/download?resourceid=2739de04-b186-4eff-ab99-410022257930&dataurl=https://od.cdc.gov.tw/eic/RODS_COVID-19.csv"

# 方法1:下載檔案後儲存，再開啟檔案讀出
res = requests.get(url)
print(res.content)

# 存檔
open("tmp_RODS_COVID-19.csv", "wb").write(res.content)

# 讀取存檔
# df = pd.read_csv("tmp_RODS_COVID-19.csv", encoding="utf-8-sig")
# df = pd.read_csv("tmp_RODS_COVID-19.csv")

# 直接讀取網站的檔案
df = pd.read_csv(url, encoding="utf-8-sig")
# df = pd.read_csv(url)

print("欄位 :")
df.columns = df.columns.str.strip()
print(df.columns.tolist())

print("------------------------------")  # 30個

print("df.info()")
df.info()

print("------------------------------")  # 30個

print("查看有哪些欄位")
print((df.keys()))

print("------------------------------")  # 30個

print(df.info())

print("------------------------------")  # 30個

print(df.head())

print("------------------------------")  # 30個

print("刪掉幾個欄位")

# 只保留確診、死亡、送驗、排除四個欄位
df.drop(["年齡別", "縣市", "縣市別代碼"], inplace=True, axis=1)

print(df.head())

print("------------------------------")  # 30個

print("讀取某一筆資料")

totaldeath = df.loc[14612, "COVID-19急診就診人次"]
print("COVID-19急診就診人次 :", totaldeath)

print("------------------------------")  # 30個

print("讀取某一欄資料")
print(df["COVID-19急診就診人次"])

print("轉換[COVID-19急診就診人次]欄位內容為整數(以利後面加總)")
df["COVID-19急診就診人次"] = df["COVID-19急診就診人次"].astype(int)

total = df.sum()["COVID-19急診就診人次"]  # 計算累積確診人數
print("累積確診人數 :", total)

"""NG
startdate = "2025/07/20"

# 只保留個案研判日、是否為境外移入、COVID-19急診就診人次 三個欄位
# df.drop(["確定病名", "縣市", "鄉鎮", "性別", "年齡層"], inplace=True, axis=1)
# 設定過濾條件(累積)
indexNames = df[df["個案研判日"] > startdate].index

# 刪除所有大於指定日期的個案
df.drop(indexNames, inplace=True)

# 設定過濾條件(今日)
indexNames = df[df["個案研判日"] != startdate].index

# 刪除所有不是指定日期的個案
df.drop(indexNames, inplace=True)

# 計算境外移入人數
imported = df[df["是否為境外移入"] == "是"].sum()["COVID-19急診就診人次"]
print("今日境外移入人數:", imported)

# 計算本土人數
domestic = df[df["是否為境外移入"] == "否"].sum()["COVID-19急診就診人次"]
print("今日本土人數:", domestic)
"""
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





# 遠端檔案存檔

url = "https://od.cdc.gov.tw/eic/Age_County_Gender_0749.csv"

res = requests.get(url)
print(res.content)

open("tmp_data.csv", "wb").write(res.content)


