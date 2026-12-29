"""
AQI綜合指標（Air Quality Index 空氣品質指標）

空氣品質指標值(AQI)

細懸浮微粒(PM2.5)
懸浮微粒(PM10)

空氣品質指標(AQI)
資料集代碼 	AQX_P_432

空氣品質指標(AQI)(歷史資料)
資料集代碼 	AQX_P_488
"""

import requests
import urllib.request  # 用來建立請求
import csv

import os
import sys
import time

import pandas as pd

import urllib3  # 外部的packages
import certifi  # https的連線方式
import ast
from bs4 import BeautifulSoup

epa_key = "kkkkkkkkkk"

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# NG 舊
url =   "https://data.epa.gov.tw/api/v2/aqx_p_432?api_key=kkkkkkkkkk&format=JSON"
# OK
url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=kkkkkkkkkk&limit=1000&sort=ImportDate%20desc&format=JSON"

print(url)
response = requests.get(url)  # 使用 get 方法透過空氣品質指標 API 取得內容
print(response.text)

response_json = response.json()  # response轉成json格式

print(response_json)

print("------------------------------------------------------------")  # 60個

def get_epa_key():
    filename = "D:/_git/vcs/_1.data/______test_files1/_key/epa_key.txt"

    filename = os.path.abspath(filename)
    if not os.path.exists(filename):  # 檢查檔案是否存在
        print("EPA_KEY 檔案不存在, 離開, 檔案 : " + filename)
        return ""

    print("讀取檔案 : " + filename)
    fo = open(filename, "r")
    epa_key = fo.read()
    fo.close()

    length = len(epa_key)
    if length != 36:
        print("EPA_KEY 錯誤, 離開")
        return ""
    return epa_key


epa_key = get_epa_key()
length = len(epa_key)
if length != 36:
    print("EPA_KEY 錯誤, 離開")
    sys.exit(1)  # 立刻退出程式

DataID = "AQX_P_432"
format = "csv"
year_month = "2023_04"
offset = "0"
limit = "100"
api_key = epa_key

print(api_key)

#無查詢條件
url = "https://data.moenv.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s" % (DataID, format, offset, limit, api_key)
print(url)
r = requests.get(url)
print(r.text)

url = "https://data.moenv.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s" % (DataID, format, year_month, offset, limit, api_key)
print(url)
r = requests.get(url)
print(r.text)

# 有查詢條件
# 條件查詢方式是使用filters參數加在API網址後：&filters="{資料字典英文欄位}",EQ,"{搜尋值}"
# ex：&filters=SiteName,EQ,馬公
filters1 = "SiteName,EQ,馬公"
filters2 = "SiteName,EQ,馬公,金門"
filters3 = "SiteName,EQ,馬公,金門|status,EQ,普通"

url = (
    "https://data.moenv.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters1)
)
print(url)

url = (
    "https://data.moenv.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters2)
)
print(url)

url = (
    "https://data.moenv.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters3)
)
print(url)

r = requests.get(url)
print(r.text)

print("------------------------------------------------------------")  # 60個

time.sleep(3)

print("讀取遠端 json 檔案")
format = "json"
url = "https://data.moenv.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s" % (DataID, format, offset, limit, api_key)
filename = "tmp_AQI_" + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + ".json";   #json檔案名稱
urllib.request.urlretrieve(url, filename) #下載遠端 json 檔案

print("------------------------------------------------------------")  # 60個

time.sleep(3)

format = "csv"
url = "https://data.moenv.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s" % (
    DataID,
    format,
    offset,
    limit,
    api_key,
)

df = pd.read_csv(url)
print(df.head())

print("------------------------------------------------------------")  # 60個

time.sleep(3)

# JSON格式
def getAQI(key, filters):
    url = f"https://data.moenv.gov.tw/api/v2/{DataID}?filters={filters}&api_key={key}&format=json"
    print(url)
    r = requests.get(url)
    print(r)
    print(r.text)
    jObj = r.json()
    r.close()
    return jObj


# filters = "sitename,EQ,桃園"
filters = "siteid,EQ,17"
data = getAQI(api_key, filters)[0]  # 只看第1筆資料, index = 0
print(type(data))

# 欄位都是小寫的
print(f"縣市: {data['county']}")
print(f"測站名稱: {data['sitename']}")
print(f"AQI: {data['aqi']}")
print(f"PM2.5: {data['pm2.5']}")

print("------------------------------------------------------------")  # 60個

time.sleep(3)

# CSV格式


def getAQI_csv(key, filters):
    url = f"https://data.moenv.gov.tw/api/v2/{DataID}?filters={filters}&api_key={key}&format=csv"
    r = requests.get(url)
    csv = r.text
    r.close()
    return csv


# filters = "sitename,EQ,桃園"
filters = "siteid,EQ,17"
lines = getAQI_csv(api_key, filters).split("\n")
fields = lines[0].split(",")
row = lines[1].split(",")

data = {}
for idx in range(len(fields)):
    data[fields[idx]] = row[idx]

# 欄位都是小寫的
print(f"縣市: {data['county']}")
print(f"測站名稱: {data['sitename']}")
print(f"AQI: {data['aqi']}")
print(f"PM2.5: {data['pm2.5']}")

print("------------------------------------------------------------")  # 60個

time.sleep(3)


def downloadAQI():
    print("開始下載資料")

    DataID = "AQX_P_432"
    format = "csv"
    limit = "1000"
    api_key = epa_key

    url = "https://data.moenv.gov.tw/api/v2/%s?format=%s&limit=%s&api_key=%s" % (
        DataID,
        format,
        limit,
        api_key,
    )
    print(url)

    # url = "https://data.moenv.gov.tw/api/v2/AQX_P_432?format=csv&limit=1000&api_key=kkkkkkkkkk"

    http = urllib3.PoolManager(
        cert_reqs="CERT_REQUIRED", ca_certs=certifi.where()
    )  # 建立https連線
    # 如下載網址為http://....則建立http連線為：http = urllib3.PoolManager()
    response = http.request("GET", url)  # 使用GET方法儲存
    if response.status == 200:
        print("下載成功")
        print(response.data)
        # 儲存檔案，建立file實體
        filename = (
            "tmp_AQI_" + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + ".csv"
        )
        file = open(filename, "wb")
        file.write(response.data)
        print("存檔成功")
        file.close()  # 關閉檔案

    else:
        print("下載失敗")
        return  # 中斷，跳出downloadAQI


downloadAQI()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

time.sleep(3)

DataID = "AQX_P_432"
format = "json"
limit = "10"
api_key = epa_key

filters1 = "SiteName,EQ,馬公"
filters2 = "SiteName,EQ,馬公,金門"
filters3 = "SiteName,EQ,馬公,金門|status,EQ,普通"

# fail
url = (
    "https://data.moenv.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters1)
)
print(url)

# fail same
url = f"https://data.moenv.gov.tw/api/v2/{DataID}?format={format}&year_month={year_month}&offset={offset}&limit={limit}&api_key={api_key}&filters={filters1}"
print(url)

# filters = "sitename,EQ,桃園"
filters = "siteid,EQ,17"

DataID = "AQX_P_432"
# ok  AQX_P_432
url = f"https://data.moenv.gov.tw/api/v2/{DataID}?filters={filters}&api_key={api_key}&format=json"
print(url)
url = f"https://data.moenv.gov.tw/api/v2/{DataID}?format=json&api_key={api_key}&filters={filters1}"
print(url)

url = f"https://data.moenv.gov.tw/api/v2/{DataID}?format=json&api_key={api_key}"
print(url)

# 讀取網頁原始碼
# html = requests.get(url).text.encode("utf-8-sig")
html = requests.get(url)
# print(html)

# 欄位都是小寫的
jsondata = html.json()

"""
# debug
#print(jsondata)
print(len(jsondata))
n = 1
for site in jsondata:
    print(f"縣市: {site['county']}")
    print(f"測站名稱: {site['sitename']}")
    print(f"AQI: {site['aqi']}")
    print(f"PM2.5: {site['pm2.5']}")
    n += 1
    if n == 10:
        break;
"""

cnt = 0
for site in jsondata:
    SiteName = site["sitename"]
    if site["pm2.5"] == "ND":
        continue
    PM25 = 0 if site["pm2.5"] == "" else int(site["pm2.5"])
    print("站名:{}   PM2.5={}".format(SiteName, PM25))
    cnt += 1
    if cnt>10:
        break

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

format = "csv"
url = f"https://data.moenv.gov.tw/api/v2/{DataID}?format={format}&api_key={api_key}"
print(url)

df = pd.read_csv(url)
print(df.head())

citylist = []  # 縣市串列
sitelist = []  # 鄉鎮串列

# 建立縣市串列
for c1 in df["county"]:
    if c1 not in citylist:  # 如果串列中無該縣市就將其加入
        citylist.append(c1)

# 建立第1個縣市的測站串列
count = 0
for c1 in df["county"]:
    if c1 == citylist[0]:  # 是第1個縣市的測站
        sitelist.append(df.iloc[count, 0])
    count += 1

print("縣市串列")
print(citylist)
print("測站串列")
print(sitelist)

print(df)

citynamelist = []  # 縣市串列

# 建立縣市串列
for c1 in df["county"]:
    if c1 not in citynamelist:  # 如果串列中無該縣市就將其加入
        citynamelist.append(c1)

print("顯示縣市")
for c1 in citynamelist:
    print(c1)

print("顯示全台灣所有測站")
n = 0
for city in df["county"]:  # 逐一取出選取縣市的測站
    # sitelist.append(df.iloc[n, 0])
    print("位於 ", city, "的測站 : ", df.iloc[n, 0])
    n += 1

print("顯示單一城市內的所有測站 及其資料")
cityname = "桃園市"
n = 0
for c1 in df["county"]:  # 逐一取出選取縣市的測站
    if c1 == cityname:
        # sitelist.append(df.iloc[n, 0])
        print("位於 ", cityname, "的測站 : ", df.iloc[n, 0], end="\t")
        pm = df.iloc[n, 2]  # 取得PM2.5的值
        if pm == "" or pm == "ND":  # 如果沒有資料
            print("站的 PM2.5 值目前無資料！")
        else:  # 如果有資料
            if int(pm) <= 35:  # 轉換為等級
                grade1 = "低"
            elif int(pm) <= 53:
                grade1 = "中"
            elif int(pm) <= 70:
                grade1 = "高"
            else:
                grade1 = "非常高"
            print("PM2.5 值為「" + str(pm) + "」：「" + grade1 + "」等級")

    n += 1

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"

response = requests.get(url)  # 使用 get 方法透過空氣品質指標 API 取得內容
response_json = response.json()  # response轉成json格式

for i in response_json:  # 依序取出 json 的每個項目
    print(i["county"] + " " + i["sitename"], end="，")  # 印出城市與地點名稱
    print("AQI:" + i["aqi"], end="，")  # 印出 AQI 數值
    print("空氣品質" + i["status"])  # 印出空氣品質狀態

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

csvfile = open("tmp_csv-aqi.csv", "w")  # 建立空白並可寫入的 CSV 檔案
csv_write = csv.writer(csvfile)  # 設定 csv_write 為寫入

url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"

response = requests.get(url)
response_json = response.json()  # response轉成json格式

output = [["county", "sitename", "aqi", "空氣品質"]]  # 設定 output 變數為二維串列，第一筆資料為開頭
for i in response_json:
    # 依序將取得的資料加入 output 中
    output.append([i["county"], i["sitename"], i["aqi"], i["status"]])
print(output)
csv_write.writerows(output)  # 多行寫入 CSV

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

county = "屏東縣"
url = "https://data.moenv.gov.tw/api/v2/aqx_p_432?api_key=kkkkkkkkkk&limit=1000&sort=ImportDate%20desc&format=csv"

# 方法1:下載檔案後儲存，再開啟檔案讀出
# res = requests.get(url)
# open("data.csv", "wb").write(res.content)
# df = pd.read_csv("data.csv")
# 方法2:直接讀取網站的檔案
df = pd.read_csv(url)
print(df.head())

# 查看有那些欄位
df.info()
# 只保留SiteName、County、AQI、Status四個欄位
df.drop(
    [
        "siteid",
        "longitude",
        "latitude",
        "publishtime",
        "so2_avg",
        "pollutant",
        "so2",
        "co",
        "no",
        "co_8hr",
        "o3",
        "o3_8hr",
        "pm10",
        "pm10_avg",
        "pm2.5",
        "pm2.5_avg",
        "no2",
        "nox",
        "wind_speed",
        "wind_direc",
    ],
    inplace=True,
    axis=1,
)

# 設定過濾條件
indexNames = df[df["county"] != county].index
# 刪除所有不是臺北市的偵測站
df.drop(indexNames, inplace=True)
# 重設索引值
df = df.reset_index(drop=True)
# 列出該縣市所有偵測站狀態
print(county, "空氣品質狀態")
for i in range(len(df)):
    print(df.loc[i, "sitename"], "(", df.loc[i, "status"], ")")
indexNames = df[df["status"] == "良好"].index
df.drop(indexNames, inplace=True)
# 重設索引值
df = df.reset_index(drop=True)

# 列出該縣市所有為達良好之偵測站
print(county, "空氣品質未達良好之偵測站")
for i in range(len(df)):
    print(df.loc[i, "sitename"], "(", df.loc[i, "status"], ")")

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


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


""" NG
#從CSV引入數據
df = pd.read_csv("https://opendata.epa.gov.tw/ws/Data/ATM00625/?$format=csv")
print(df)

#選出高雄市的數據

df1 = df.set_index(["county"])
df1.loc["高雄市"]
"""


""" NG
url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"

try:
    response = requests.get(url)  # 將檔案下載至aqijsons
    print("下載成功")
except Exception as err:
    print("下載失敗")

print(response.text)  # 列印所下載的json檔案

fn = "tmp_aqi.json"  # 建立欲儲存的json檔案
with open(fn, "w") as fp:
    json.dump(response.json(), fp)  # 寫入json檔案至tmp_aqi.json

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

import hashlib

url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"

try:
    response = requests.get(url)  # 將檔案下載至htmlfile
    print("下載成功")
except Exception as err:
    print("下載失敗")

data = hashlib.md5()
data.update(response.text.encode("utf-8"))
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
    with open(fn, "w") as fp:
        json.dump(response.json(), fp)  # 寫入json檔案至newaqi.json


def save_hashvalue():
    """儲存哈希值至hashvalue.txt"""
    with open(fn_hash, "w") as fileobj:
        fileobj.write(newhash)  # 寫入哈希值至hashvalue.txt


def cal_hashvalue():
    """計算hash value"""
    data = hashlib.md5()
    data.update(response.text.encode("utf-8"))
    hashdata = data.hexdigest()
    return hashdata  # 傳回哈希值


""" NG
url = "http://opendata.epa.gov.tw/webapi/Data/REWIQA/?$orderby=SiteName&$\
skip=0&$top=1000&format=json"

try:
    response = requests.get(url)  # 將檔案下載至aqijsons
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

