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

print("------------------------------------------------------------")  # 60個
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

"""
#無查詢條件
url = 'https://data.epa.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s' % (DataID, format, offset, limit, api_key)
print(url)
r = requests.get(url)
print(r.text)
"""

"""
#無查詢條件
url = 'https://data.epa.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s' % (DataID, format, year_month, offset, limit, api_key)
print(url)
r = requests.get(url)
print(r.text)
"""

# 有查詢條件
# 條件查詢方式是使用filters參數加在API網址後：&filters='{資料字典英文欄位}',EQ,'{搜尋值}‘
# ex：&filters=SiteName,EQ,馬公
filters1 = "SiteName,EQ,馬公"
filters2 = "SiteName,EQ,馬公,金門"
filters3 = "SiteName,EQ,馬公,金門|status,EQ,普通"

url = (
    "https://data.epa.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters1)
)
print(url)

url = (
    "https://data.epa.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters2)
)
print(url)

url = (
    "https://data.epa.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters3)
)
print(url)

r = requests.get(url)
print(r.text)

print("------------------------------------------------------------")  # 60個


time.sleep(3)
""" fail SSL
print('讀取遠端 json 檔案')
format = 'json'
url = 'https://data.epa.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s' % (DataID, format, offset, limit, api_key)
filename = 'tmp_AQI_' + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + '.json';   #json檔案名稱
urllib.request.urlretrieve(url, filename) #下載遠端 json 檔案


"""

print("------------------------------------------------------------")  # 60個

time.sleep(3)

format = "csv"
url = "https://data.epa.gov.tw/api/v2/%s?format=%s&offset=%s&limit=%s&api_key=%s" % (
    DataID,
    format,
    offset,
    limit,
    api_key,
)

data = pd.read_csv(url)

print(data)

print("------------------------------------------------------------")  # 60個

time.sleep(3)


# JSON格式
def getAQI(key, filters):
    url = f"https://data.epa.gov.tw/api/v2/{DataID}?filters={filters}&api_key={key}&format=json"
    print(url)
    r = requests.get(url)
    jObj = r.json()["records"]
    r.close()
    return jObj


# filters = 'sitename,EQ,桃園'
filters = "siteid,EQ,17"
data = getAQI(api_key, filters)[0]  # 只看第1筆資料, index = 0
# 欄位都是小寫的
print(f'縣市: {data["county"]}')
print(f'測站名稱: {data["sitename"]}')
print(f'AQI: {data["aqi"]}')
print(f'PM2.5: {data["pm2.5"]}')

print("------------------------------------------------------------")  # 60個

time.sleep(3)

# CSV格式


def getAQI_csv(key, filters):
    url = f"https://data.epa.gov.tw/api/v2/{DataID}?filters={filters}&api_key={key}&format=csv"
    r = requests.get(url)
    csv = r.text
    r.close()
    return csv


# filters = 'sitename,EQ,桃園'
filters = "siteid,EQ,17"
lines = getAQI_csv(api_key, filters).split("\n")
fields = lines[0].split(",")
row = lines[1].split(",")
data = {}
for idx in range(len(fields)):
    data[fields[idx]] = row[idx]
# 欄位都是小寫的
print(f'縣市: {data["county"]}')
print(f'測站名稱: {data["sitename"]}')
print(f'AQI: {data["aqi"]}')
print(f'PM2.5: {data["pm2.5"]}')

print("------------------------------------------------------------")  # 60個

time.sleep(3)


def downloadAQI():
    print("開始下載資料")

    DataID = "AQX_P_432"
    format = "csv"
    limit = "1000"
    api_key = epa_key

    url = "https://data.epa.gov.tw/api/v2/%s?format=%s&limit=%s&api_key=%s" % (
        DataID,
        format,
        limit,
        api_key,
    )
    print(url)

    # url = 'https://data.epa.gov.tw/api/v2/AQX_P_432?format=csv&limit=1000&api_key=xxxxxx'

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

# fail
url = (
    "https://data.epa.gov.tw/api/v2/%s?format=%s&year_month=%s&offset=%s&limit=%s&api_key=%s&filters=%s"
    % (DataID, format, year_month, offset, limit, api_key, filters1)
)
print(url)
# fail same
url = f"https://data.epa.gov.tw/api/v2/{DataID}?format={format}&year_month={year_month}&offset={offset}&limit={limit}&api_key={api_key}&filters={filters1}"
print(url)

# filters = 'sitename,EQ,桃園'
filters = "siteid,EQ,17"

DataID = "AQX_P_432"
# ok  AQX_P_432
url = f"https://data.epa.gov.tw/api/v2/{DataID}?filters={filters}&api_key={api_key}&format=json"
print(url)
url = f"https://data.epa.gov.tw/api/v2/{DataID}?format=json&api_key={api_key}&filters={filters1}"
print(url)

url = f"https://data.epa.gov.tw/api/v2/{DataID}?format=json&api_key={api_key}"
print(url)

# 讀取網頁原始碼
# html = requests.get(url).text.encode('utf-8-sig')
html = requests.get(url)
# print(html)

# 欄位都是小寫的
jsondata = html.json()["records"]

"""
# debug
#print(jsondata)
print(len(jsondata))
n = 1
for site in jsondata:
    print(f'縣市: {site["county"]}')
    print(f'測站名稱: {site["sitename"]}')
    print(f'AQI: {site["aqi"]}')
    print(f'PM2.5: {site["pm2.5"]}')
    n += 1
    if n == 10:
        break;
"""

n = 1
for site in jsondata:
    SiteName = site["sitename"]
    if site["pm2.5"] == "ND":
        continue
    PM25 = 0 if site["pm2.5"] == "" else int(site["pm2.5"])
    print("站名:{}   PM2.5={}".format(SiteName, PM25))
    n += 1

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = f"https://data.epa.gov.tw/api/v2/{DataID}?format={format}&api_key={api_key}"
print(url)

data = pd.read_csv(url)

citylist = []  # 縣市串列
sitelist = []  # 鄉鎮串列

# 建立縣市串列
for c1 in data["county"]:
    if c1 not in citylist:  # 如果串列中無該縣市就將其加入
        citylist.append(c1)

# 建立第1個縣市的測站串列
count = 0
for c1 in data["county"]:
    if c1 == citylist[0]:  # 是第1個縣市的測站
        sitelist.append(data.iloc[count, 0])
    count += 1

print("縣市串列")
print(citylist)
print("測站串列")
print(sitelist)

print(data)

citynamelist = []  # 縣市串列

# 建立縣市串列
for c1 in data["county"]:
    if c1 not in citynamelist:  # 如果串列中無該縣市就將其加入
        citynamelist.append(c1)

print("顯示縣市")
for c1 in citynamelist:
    print(c1)

print("顯示全台灣所有測站")
n = 0
for city in data["county"]:  # 逐一取出選取縣市的測站
    # sitelist.append(data.iloc[n, 0])
    print("位於 ", city, "的測站 : ", data.iloc[n, 0])
    n += 1

print("顯示單一城市內的所有測站 及其資料")
cityname = "桃園市"
n = 0
for c1 in data["county"]:  # 逐一取出選取縣市的測站
    if c1 == cityname:
        # sitelist.append(data.iloc[n, 0])
        print("位於 ", cityname, "的測站 : ", data.iloc[n, 0], end="\t")
        pm = data.iloc[n, 2]  # 取得PM2.5的值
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

""" 改了
# 2022/12 時氣象局有修改了 API 內容，將部份大小寫混合全改成小寫，因此程式碼也跟著修正
url = "https://data.epa.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"

response = requests.get(url)  # 使用 get 方法透過空氣品質指標 API 取得內容
response_json = response.json()  # response轉成json格式

for i in response_json["records"]:  # 依序取出 records 內容的每個項目
    print(i["county"] + " " + i["sitename"], end="，")  # 印出城市與地點名稱
    print("AQI:" + i["aqi"], end="，")  # 印出 AQI 數值
    print("空氣品質" + i["status"])  # 印出空氣品質狀態

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

csvfile = open("tmp_csv-aqi.csv", "w")  # 建立空白並可寫入的 CSV 檔案
csv_write = csv.writer(csvfile)  # 設定 csv_write 為寫入

url = "https://data.epa.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"

response = requests.get(url)
response_json = response.json()  # response轉成json格式

output = [["county", "sitename", "aqi", "空氣品質"]]  # 設定 output 變數為二維串列，第一筆資料為開頭
for i in response_json["records"]:
    # 依序將取得的資料加入 output 中
    output.append([i["county"], i["sitename"], i["aqi"], i["status"]])
print(output)
csv_write.writerows(output)  # 多行寫入 CSV
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" NG
url = "一般天氣預報 - 今明 36 小時天氣預報 JSON 連結"

response = requests.get(url)  # 取得 JSON 檔案的內容為文字
response_json = response.json()  # response轉成json格式

location = response_json["cwbopendata"]["dataset"]["location"]  # 取出 location 的內容
for i in location:
    print(f"{i}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "一般天氣預報 - 今明 36 小時天氣預報 JSON 連結"

response = requests.get(url)  # 取得 JSON 檔案的內容為文字
response_json = response.json()  # response轉成json格式

location = response_json["cwbopendata"]["dataset"]["location"]
for i in location:
    city = i["locationName"]  # 縣市名稱
    wx8 = i["weatherElement"][0]["time"][0]["parameter"]["parameterName"]  # 天氣現象
    maxt8 = i["weatherElement"][1]["time"][0]["parameter"]["parameterName"]  # 最高溫
    mint8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]  # 最低溫
    ci8 = i["weatherElement"][3]["time"][0]["parameter"]["parameterName"]  # 舒適度
    pop8 = i["weatherElement"][4]["time"][0]["parameter"]["parameterName"]  # 降雨機率
    print(f"{city}未來 8 小時{wx8}，最高溫 {maxt8} 度，最低溫 {mint8} 度，降雨機率 {pop8} %")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "你的氣象觀測資料 JSON 網址"

response = requests.get(url)
response_json = response.json()  # response轉成json格式

location = response_json["cwbopendata"]["location"]
for i in location:
    name = i["locationName"]  # 測站地點
    city = i["parameter"][0]["parameterValue"]  # 城市
    area = i["parameter"][2]["parameterValue"]  # 行政區
    print(city, area, name)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "你的氣象觀測資料 JSON 網址"

response = requests.get(url)
response_json = response.json()  # response轉成json格式

location = response_json["cwbopendata"]["location"]
for i in location:
    name = i["locationName"]  # 測站地點
    city = i["parameter"][0]["parameterValue"]  # 城市
    area = i["parameter"][2]["parameterValue"]  # 行政區
    temp = i["weatherElement"][3]["elementValue"]["value"]  # 氣溫
    humd = round(
        float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1
    )  # 相對濕度
    r24 = i["weatherElement"][6]["elementValue"]["value"]  # 累積雨量

    print(city, area, name, f"{temp} 度", f"相對濕度 {humd}%", f"累積雨量 {r24}mm")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "你的氣象觀測資料 JSON 網址"

response = requests.get(url)
response_json = response.json()  # response轉成json格式

location = response_json["cwbopendata"]["location"]
weather = {}  # 新增一個 weather 字典
for i in location:
    name = i["locationName"]
    city = i["parameter"][0]["parameterValue"]
    area = i["parameter"][2]["parameterValue"]
    temp = i["weatherElement"][3]["elementValue"]["value"]
    humd = round(float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1)
    r24 = i["weatherElement"][6]["elementValue"]["value"]
    msg = f"{temp} 度，相對濕度 {humd}%，累積雨量 {r24}mm"  # 組合成天氣描述
    try:
        weather[city][name] = msg  # 記錄地區和描述
    except:
        weather[city] = {}  # 如果每個縣市不是字典，建立第二層字典
        weather[city][name] = msg  # 記錄地區和描述

show = ""
for i in weather:
    show = show + i + ","  # 列出可輸入的縣市名稱
show = show.strip(",")  # 移除結尾逗號
a = input(f"請輸入下方其中一個縣市\n( {show} )\n")  # 讓使用者輸入縣市名稱

show = ""
for i in weather[a]:
    show = show + i + ","  # 列出可輸入的地點名稱
show = show.strip(",")  # 移除結尾逗號
b = input(f"請輸入{a}的其中一個地點\n( {show} )\n")  # 讓使用者輸入觀測地點名稱
print(f"{a}{b}，{weather[a][b]}。")  # 顯示結果
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


county = "屏東縣"
url = "https://data.epa.gov.tw/api/v1/aqx_p_432?limit=1000&api_key=keykeykey&sort=ImportDate%20desc&format=csv"
# 方法1:下載檔案後儲存，再開啟檔案讀出
# res = requests.get(url)
# open('data.csv','wb').write(res.content)
# df=pd.read_csv('data.csv')
# 方法2:直接讀取網站的檔案
df = pd.read_csv(url)
# 查看有那些欄位
df.info()
# 只保留SiteName、County、AQI、Status四個欄位
df.drop(
    [
        "SiteId",
        "Longitude",
        "Latitude",
        "PublishTime",
        "SO2_AVG",
        "Pollutant",
        "SO2",
        "CO",
        "NO",
        "CO_8hr",
        "O3",
        "O3_8hr",
        "PM10",
        "PM10_AVG",
        "PM2.5",
        "PM2.5_AVG",
        "NO2",
        "NOx",
        "WindSpeed",
        "WindDirec",
    ],
    inplace=True,
    axis=1,
)

# 設定過濾條件
indexNames = df[df["County"] != county].index
# 刪除所有不是臺北市的偵測站
df.drop(indexNames, inplace=True)
# 重設索引值
df = df.reset_index(drop=True)
# 列出該縣市所有偵測站狀態
print(county, "空氣品質狀態")
for i in range(len(df)):
    print(df.loc[i, "SiteName"], "(", df.loc[i, "Status"], ")")
indexNames = df[df["Status"] == "良好"].index
df.drop(indexNames, inplace=True)
# 重設索引值
df = df.reset_index(drop=True)

# 列出該縣市所有為達良好之偵測站
print(county, "空氣品質未達良好之偵測站")
for i in range(len(df)):
    print(df.loc[i, "SiteName"], "(", df.loc[i, "Status"], ")")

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
