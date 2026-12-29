# 天氣小助理

"""
中央氣象署 Central Weather Administration

中央氣象署氣象資料開放平臺 https://opendata.cwa.gov.tw/index

找
一般天氣預報-今明36小時天氣預報 F-C0032-001

找檔案下載 JSON 複製捷徑

https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-C0032-001?Authorization=CWB-XXXXXXX&downloadType=WEB&format=JSON
"""

import os
import re
import sys
import time
import json
import pandas
import datetime
import requests
import pandas as pd
from bs4 import BeautifulSoup

cwa_key = "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE"
doc_name = "F-C0032-001"  # 一般天氣預報-今明36小時天氣預報

print("------------------------------------------------------------")  # 60個

url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/%s" % doc_name
params = {
    "Authorization": "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE",
    "format": "JSON",
    "locationName": "新竹市",
}

response = requests.get(url, params=params)

# print(response.text) #跟官方取得的json資料一樣
# print(response.status_code)

if response.status_code == 200:
    data = json.loads(response.text)

    location = data["records"]["location"][0]["locationName"]  # 地點
    weather_elements = data["records"]["location"][0]["weatherElement"]
    start_time = weather_elements[0]["time"][0]["startTime"]
    start_time_d = time.strftime("%m/%d")  # 預測時間啟始
    end_time = weather_elements[0]["time"][0]["endTime"]  # 預測時間結束
    weather_stat = weather_elements[0]["time"][0]["parameter"]["parameterName"]  # 天氣狀況
    rain_pos = weather_elements[1]["time"][0]["parameter"]["parameterName"]  # 下雨機率
    min_tem = weather_elements[2]["time"][0]["parameter"]["parameterName"]  # 最低溫度
    comfort = weather_elements[3]["time"][0]["parameter"]["parameterName"]  # 舒適度
    max_tem = weather_elements[4]["time"][0]["parameter"]["parameterName"]  # 最高溫度

    print(
        "天氣資料 :",
        location,
        start_time_d,
        weather_stat,
        rain_pos,
        min_tem,
        comfort,
        max_tem,
    )

    message = f"今天{start_time_d}，\n{location}天氣:{weather_stat}\n"
    message += f"降雨機率: {rain_pos}%\n"
    message += f"舒適度: {comfort}\n"
    message += f"溫度: {min_tem}°C~{max_tem}°C\n"
    message += f"時間: {start_time_d} ~ {end_time}"  # 預測時間

    if int(rain_pos) > 60:
        message += f"帶把傘吧！有可能會下雨喔"
    if int(min_tem) < 15:
        message += f"今天會很冷，要穿暖一點"
    if int(max_tem) > 30:
        message += f"今天會超熱，喝杯飲料解渴吧!"

    print(message)
else:
    print("無法取得天氣資訊")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 取得所有地區資料，再找出特定資料

doc_name = "F-C0032-001"  # 一般天氣預報-今明36小時天氣預報

url = (
    "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&downloadType=WEB&format=JSON"
    % (doc_name, cwa_key)
)
print(url)

datas = requests.get(url).json()
# print(datas)
column = ["天氣狀況", "最高溫", "最低溫", "舒適度", "降雨機率(%)"]
city_name = "新竹市"
weather = city_name + "天氣資料：\n"

for data in datas["cwaopendata"]["dataset"]["location"]:
    if data["locationName"] == city_name:
        for i in range(len(data["weatherElement"])):
            weather += column[i] + ":"
            weather += (
                data["weatherElement"][i]["time"][0]["parameter"]["parameterName"]
                + "\n"
            )
        weather = weather[:-1]  # 移除最後一個換行
        break
print(weather)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("下載氣象局資料")

import zipfile
import urllib.request

# doc_name = "F-A0012-001"  # 海面天氣預報-海面天氣預報
# res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&format=XML" % (doc_name, cwa_key)

doc_name = "F-D0047-093"  # 鄉鎮天氣預報-全臺灣各鄉鎮市區預報資料
res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s" % (
    doc_name,
    cwa_key,
)
print(res)

urllib.request.urlretrieve(res, "tmp_F-D0047-093.zip")

f = zipfile.ZipFile("tmp_F-D0047-093.zip")

# 臺灣各縣市鄉鎮未來3天天氣預報 中 / 英
for filename in ["63_72hr_CH.xml", "63_72hr_EN.xml"]:
    print(filename)
    try:
        data = f.read(filename).decode("utf8")
        print(data)
        print("---------------")  # 15個
    except:
        break
f.close()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# https://openweathermap.org/
# https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API key}

API_KEY = "xxxx"  # openweathermap_key.txt
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city = "Hsinchu"
request_url = f"{BASE_URL}?appid={API_KEY}&q={city}"
response = requests.get(request_url)

# print(response.text)
# print(response.status_code)

if response.status_code == 200:
    data = response.json()
    # print(data)

    print("地點 :", data["name"])
    print("東經 :", data["coord"]["lon"])
    print("北緯 :", data["coord"]["lat"])

    print("時間 :", data["dt"])
    print("國家 :", data["sys"]["country"])
    print("日出 :", data["sys"]["sunrise"])
    print("日落 :", data["sys"]["sunset"])

    weather = data["weather"][0]["description"]
    print("天氣 :", weather)

    temperature = round(data["main"]["temp"] - 273.15, 2)
    print("溫度 :", temperature, " 度C")

    print("主要 :", data["weather"][0]["main"])
    print("描述 :", data["weather"][0]["description"])

    print("溫度 :", data["main"]["temp"])
    print("體感溫度 :", data["main"]["feels_like"])
    print("最低溫 :", data["main"]["temp_min"])
    print("最高溫 :", data["main"]["temp_max"])
    print("氣壓 :", data["main"]["pressure"])
    print("濕度 :", data["main"]["humidity"])
else:
    print("找不到資料")


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

csv_filename = "tmp_district.csv"


def get_city_data(town1, town2):
    print("get_city_data :", town1, town2)
    """
    # 檢查是否有鄉鎮市區代碼檔
    if not os.path.isfile(csv_filename):
        # 行政院主計總處與內政部戶政司村里代碼對照表
        df = pd.read_excel(
            "https://www.stat.gov.tw/public/Attachment/712693030RPKUP4RX.xlsx", header=3
        )
        df.drop(
            columns=["縣市代碼", "村里代碼", "村里名稱", "村里代碼", "村里代碼.1"], axis=1, inplace=True
        )
        df.drop_duplicates(inplace=True)
        df.to_csv(csv_filename, encoding="big5", index=False)

    dftown = pd.read_csv(csv_filename, encoding="big5")  # 區鄉鎮名稱代碼資料

    dfs = dftown[(dftown["縣市名稱"] == town1) & (dftown["區鄉鎮名稱"] == town2)]
    """
    dfs = [1, 2, 4]

    if len(dfs) > 0:  # 區鄉鎮名稱存在
        # town_no = str(dfs.iloc[0, 1])
        town_no = "6300100"
        url = (
            "https://www.cwa.gov.tw/V8/C/W/Town/MOD/3hr/" + town_no + "_3hr_PC.html"
        )  # 三日預報網頁
        print(url)
        res = requests.get(url)
        res.encoding = "utf-8"
        soup = BeautifulSoup(res.text, "lxml")
        print(soup)

        # 整理時間日期欄
        for t in soup.find_all("span", class_="t"):
            t.replaceWith(t.text + ",")
        for d in soup.find_all("span", class_="d"):
            d.replaceWith(d.text)
        # 整理天氣示意圖欄
        for img in soup.find_all("img"):
            img.replaceWith(img.get("alt"))
        # 整理溫度及體感溫度欄
        for c in soup.find_all("span", class_="tem-C"):
            c.replaceWith(c.text)
        for f in soup.find_all("span", class_="tem-F"):
            f.replaceWith("")
        # 整理蒲福風級
        for w1 in soup.find_all("span", class_="wind_1"):
            w1.replaceWith(w1.text + ",")
        for w2 in soup.find_all("span", class_="wind_2"):
            w2.replaceWith("")

        # pandas讀取表格
        df = pd.read_html(str(soup))[0]
        df = pd.read_html(str(soup), header=None)[0]
        # 資料轉置
        df1 = df.T
        # 刪除不需要的欄
        df1.drop(columns=[1, 3, 5, 7, 9, 11], axis=1, inplace=True)
        # 重設索引
        df1.reset_index(inplace=True)
        # 將index拆分成時間、日期二欄
        df1[["時間", "日期"]] = df1["index"].str.split(",", expand=True)
        # 將10拆分成蒲福風級、風向二欄
        df1[["蒲福風級", "風向"]] = df1[10].str.split(",", expand=True)
        # 刪除index及10二欄
        df1.drop(columns=["index", 10], inplace=True)
        # 修改欄位名稱
        columns = [
            "天氣狀況",
            "溫度",
            "降雨機率",
            "體感溫度",
            "相對溼度",
            "舒適度",
            "時間",
            "日期",
            "蒲福風級",
            "風向",
        ]
        df1.columns = columns
        # 欄位重新排序
        df1 = df1[
            ["時間", "日期", "天氣狀況", "溫度", "降雨機率", "體感溫度", "相對溼度", "舒適度", "蒲福風級", "風向"]
        ]
        # 轉為json回傳
        print(df1.to_json(orient="records", force_ascii=False))
        return
    else:
        print("無此鄉鎮市區名稱")
        return


town1 = "台北市"
town2 = "文山區"
get_city_data(town1, town2)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def createDF():
    global df
    year3 = []  # 存三天的年份資料(防止剛好跨年)
    colspans = []  # 存colspan數值
    dates = []  # 存日期
    days = []  # 存星期幾
    url = "https://www.cwa.gov.tw/V8/C/W/Town/Town.html?TID=1000403"
    html_data = requests.get(url)
    html_data.encoding = "utf-8"

    soup = BeautifulSoup(html_data.text, "html.parser")
    print(soup.prettify())  # prettify()這個函數可以將DOM tree以比較美觀的方式印出。

    trs = soup.find_all("tr")  # 取得所有「tr」標籤

    year3.append("%d" % datetime.datetime.now().year)
    year3.append(
        "%d" % (datetime.datetime.now() + datetime.timedelta(days=1)).year
    )  # 第二天年份
    year3.append(
        "%d" % (datetime.datetime.now() + datetime.timedelta(days=2)).year
    )  # 第三天年份

    print(trs)
    """
    tdall = trs[0].findAll("td")  #第1列:月、日及星期
    k=0
    for i in range(len(tdall)): 
        td = tdall[i]
        if i > 0:  #從第二個td開始處理
            if td.has_attr("colspan"):  #如果有colspan標籤
                colspans.append(td.attrs["colspan"])  #取得colspan屬性值
            else:
                colspans.append("1")
            monthdate = re.findall("\d+", td.text)  #取得月日,如05/02
            dates.append(year3[k] + "-" + monthdate[0] + "-" + monthdate[1])
            days.append(re.findall("[一|二|三|四|五|六|日]", td.text)[0]) #取得星期"幾"
            k+=1
    
    #處理第前2列
    ts = []  #存日期及時間
    weekdays = []  #存星期幾
    hours = trs[1].findAll("span")
    k = 0
    for i in range(0, len(colspans)):  
        for j in range(0, int(colspans[i])):  #複複取值
            ts.append(dates[i] + " " + hours[k].text)  #日期+時間
            k+=1
            weekdays.append("星期" + days[i])
    df["日期時間"] = ts
    df["星期"] = weekdays
    
    #處理第3列
    wxs = []  #存天氣狀況
    for img in trs[2].findAll("img"):
        wxs.append(img.attrs["alt"])  #文字資料位於alt屬性
    df["天氣狀況"] = wxs
    
    #處理第9列以外的第4到10列
    vals = []  
    for i in range(3, 10):
        if i != 8:  #排除第9列
            tdall = trs[i].findAll("td")
            for j in range(len(tdall)):
                td = tdall[j]    
                if j > 0:  #從第2列開始才是資料
                    vals.append(td.text)
            df.iloc[:,i] = vals
            vals = []
    
    #處理第9列
    pops = []  #存降雨機率
    rep = 0  #重複次數
    tdall = trs[8].findAll("td")
    for i in range(len(tdall)): 
        td = tdall[i]
        if i > 0:
            if td.has_attr("colspan"):  #如果colspan存在
                rep = int(td.attrs["colspan"])  #colspan屬性值就是重複次數
            else:
                rep = 1  #若沒colspan就不重複取值
            for j in range(0, rep):  #重複取值
                pops.append(td.text)
    df["降雨機率"] = pops
    """


print("抓取中央氣象局網頁資料 用 BeautifulSoup 解讀")

global df
columns = [
    "日期時間",
    "星期",
    "天氣狀況",
    "溫度",
    "體感溫度",
    "蒲福風級",
    "風向",
    "相對溼度",
    "降雨機率",
    "舒適度",
]  # 欄位名稱
df = pandas.DataFrame(columns=columns)  # 建立DataFrame
createDF()  # 擷取天氣資料

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# new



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

