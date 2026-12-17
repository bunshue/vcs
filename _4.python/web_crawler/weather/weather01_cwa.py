# 天氣小助理

# 中央氣象署 Central Weather Administration

import re
import sys
import time
import json
import pandas
import datetime
import requests
from bs4 import BeautifulSoup


def get_weather_data():
    doc_name = "F-C0032-001"
    # url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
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
        weather_stat = weather_elements[0]["time"][0]["parameter"][
            "parameterName"
        ]  # 天氣狀況
        rain_pos = weather_elements[1]["time"][0]["parameter"]["parameterName"]  # 下雨機率
        min_tem = weather_elements[2]["time"][0]["parameter"]["parameterName"]  # 最低溫度
        comfort = weather_elements[3]["time"][0]["parameter"]["parameterName"]  # 舒適度
        max_tem = weather_elements[4]["time"][0]["parameter"]["parameterName"]  # 最高溫度
        # print(location, start_time_d, weather_stat, rain_pos, min_tem, comfort, max_tem)
        return location, start_time_d, weather_stat, rain_pos, min_tem, comfort, max_tem
    else:
        print("error:cannot get data")
        return None


weather_data = get_weather_data()

print("天氣資料")
print(weather_data)

message = ""
if len(weather_data) == 0:
    message += "\n [ERROR] 無法取得天氣資訊"
else:
    #    0         1              2             3     4    5       6
    # ('新竹市', '12/17', '陰時多雲短暫陣雨', '30', '21', '舒適', '24')
    message += f"今天{weather_data[1]}，\n{weather_data[0]}天氣:{weather_data[2]}\n"
    message += f"降雨機率: {weather_data[3]}%\n"
    message += f"舒適度: {weather_data[5]}\n"
    message += f"溫度: {weather_data[4]}°C~{weather_data[6]}°C\n"
    # message += f"時間: {weather_data[1]} ~ {weather_data[2]}" # 預測時間
    print(message)

    if int(weather_data[3]) > 60:
        message += f"帶把傘吧！有可能會下雨喔"
    if int(weather_data[4]) < 15:
        message += f"今天會很冷，要穿暖一點"
    if int(weather_data[6]) > 30:
        message += f"今天會超熱，喝杯飲料解渴吧!"

print(message)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


user_key = "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE"
doc_name = "F-C0032-001"

cities = ["臺北", "新北", "桃園", "臺中", "臺南", "高雄", "基隆", "新竹", "嘉義"]  # 市
counties = ["苗栗", "彰化", "南投", "雲林", "嘉義", "屏東", "宜蘭", "花蓮", "臺東", "澎湖", "金門", "連江"]  # 縣

result = ""
city = "新竹"
counties = "雲林"

flagcity = False  # 檢查是否為縣市名稱
city = city.replace("台", "臺")  # 氣象局資料使用「臺」
if city in cities:  # 加上「市」
    city += "市"
    flagcity = True
elif city in counties:  # 加上「縣」
    city += "縣"
    flagcity = True
if flagcity:  # 是縣市名稱
    weather = city + "天氣資料：\n"
    api_link = (
        "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&downloadType=WEB&format=JSON"
        % (doc_name, user_key)
    )
    datas = requests.get(api_link).json()
    print(datas)
    column = ["天氣狀況", "最高溫", "最低溫", "舒適度", "降雨機率(%)"]
    for data in datas["cwaopendata"]["dataset"]["location"]:
        if data["locationName"] == city:
            for i in range(len(data["weatherElement"])):
                weather += column[i] + ":"
                weather += (
                    data["weatherElement"][i]["time"][0]["parameter"]["parameterName"]
                    + "\n"
                )
            weather = weather[:-1]  # 移除最後一個換行
            break
    print(weather)
else:
    print("無此地點天氣資料！")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
"""
print("下載氣象局資料 NG")

import zipfile
import urllib.request

cwa_key = "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE"
# doc_name = 'F-A0012-001'
# res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&format=XML" % (doc_name, cwa_key)
doc_name = "F-D0047-093"
res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s" % (
    doc_name,
    cwa_key,
)

urllib.request.urlretrieve(res, "F-D0047-093.zip")
f = zipfile.ZipFile("F-D0047-093.zip")

for filename in ["63_72hr_CH.xml", "63_72hr_EN.xml"]:
    try:
        data = f.read(filename).decode("utf8")
        print(data)
    except:
        break
f.close()
"""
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

cwa_key = "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE"

"""
url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
params = {
    "Authorization": cwa_key,
    "locationName": "新竹市",
}
"""

doc_name = "F-C0032-001"

url = (
    "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?downloadType=WEB&format=JSON&Authorization=%s"
    % (doc_name, cwa_key)
)
datas = requests.get(url).json()

column = ["天氣狀況", "最高溫", "最低溫", "舒適度", "降雨機率(%)"]
county = "新竹市"
print(county)

for data in datas["cwaopendata"]["dataset"]["location"]:
    if data["locationName"] == county.replace("台", "臺"):
        # print(type(data['weatherElement']))
        # print(data['weatherElement'])
        for i in range(len(data["weatherElement"])):
            # print(i)
            print(column[i], end=" : ")
            print(data["weatherElement"][i]["time"][0]["parameter"]["parameterName"])
        break
else:
    print("沒有相關資料！")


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
    tdall = trs[0].findAll('td')  #第1列:月、日及星期
    k=0
    for i in range(len(tdall)): 
        td = tdall[i]
        if i > 0:  #從第二個td開始處理
            if td.has_attr('colspan'):  #如果有colspan標籤
                colspans.append(td.attrs['colspan'])  #取得colspan屬性值
            else:
                colspans.append("1")
            monthdate = re.findall('\d+', td.text)  #取得月日,如05/02
            dates.append(year3[k] + '-' + monthdate[0] + '-' + monthdate[1])
            days.append(re.findall('[一|二|三|四|五|六|日]', td.text)[0]) #取得星期"幾"
            k+=1
    
    #處理第前2列
    ts = []  #存日期及時間
    weekdays = []  #存星期幾
    hours = trs[1].findAll('span')
    k = 0
    for i in range(0, len(colspans)):  
        for j in range(0, int(colspans[i])):  #複複取值
            ts.append(dates[i] + ' ' + hours[k].text)  #日期+時間
            k+=1
            weekdays.append('星期' + days[i])
    df['日期時間'] = ts
    df['星期'] = weekdays
    
    #處理第3列
    wxs = []  #存天氣狀況
    for img in trs[2].findAll('img'):
        wxs.append(img.attrs['alt'])  #文字資料位於alt屬性
    df['天氣狀況'] = wxs
    
    #處理第9列以外的第4到10列
    vals = []  
    for i in range(3, 10):
        if i != 8:  #排除第9列
            tdall = trs[i].findAll('td')
            for j in range(len(tdall)):
                td = tdall[j]    
                if j > 0:  #從第2列開始才是資料
                    vals.append(td.text)
            df.iloc[:,i] = vals
            vals = []
    
    #處理第9列
    pops = []  #存降雨機率
    rep = 0  #重複次數
    tdall = trs[8].findAll('td')
    for i in range(len(tdall)): 
        td = tdall[i]
        if i > 0:
            if td.has_attr('colspan'):  #如果colspan存在
                rep = int(td.attrs['colspan'])  #colspan屬性值就是重複次數
            else:
                rep = 1  #若沒colspan就不重複取值
            for j in range(0, rep):  #重複取值
                pops.append(td.text)
    df['降雨機率'] = pops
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
