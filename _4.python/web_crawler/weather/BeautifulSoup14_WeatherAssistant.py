# 天氣小助理

# 中央氣象署 Central Weather Administration

import sys
import time
import json
import requests


import requests
import time
import json


def get_weather_data():
    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"

    params = {
        "Authorization": "CWB-6991B53F-ABFF-4CFE-A16D-4E689066F1DE",
        "format": "JSON",
        "locationName": "新北市",
    }
    response = requests.get(url, params=params)

    # print(response.text) #跟官方取得的json資料一樣
    # print(response.status_code)

    if response.status_code == 200:
        data = json.loads(response.text)

        location = data["records"]["location"][0]["locationName"]
        weather_elements = data["records"]["location"][0]["weatherElement"]
        start_time = weather_elements[0]["time"][0]["startTime"]
        start_time_d = time.strftime("%m/%d")
        end_time = weather_elements[0]["time"][0]["endTime"]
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


def line_notify(data):
    token = "gTDR3X2Qn6RJ2kdpFI0DQSBKKfC0Qs6pUWGKLN1E0G2"
    message = "may you have a wonderful day!"

    print("取得資料")
    print(data)

    if len(data) == 0:
        message += "\n [ERROR] 無法取得天氣資訊"
    else:
        message += f"今天{data[1]}，\n{data[0]}天氣:{data[2]}\n"
        message += f"降雨機率: {data[3]}%\n"
        message += f"舒適度: {data[5]}\n"
        message += f"溫度: {data[4]}°C~{data[6]}°C\n"
        print(message)

        if int(data[3]) > 60:
            message += f"帶把傘吧！有可能會下雨喔"
        if int(data[4]) < 15:
            message += f"今天會很冷，要穿暖一點"
        if int(data[6]) > 30:
            message += f"今天會超熱，喝杯飲料解渴吧!"

    print("LINE傳送訊息")
    print(message)


weather_data = get_weather_data()
print(weather_data)

line_notify(weather_data)

sys.exit()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

def get_cwa_key():
    filename = "D:/_git/vcs/_1.data/______test_files1/_key/cwa_key.txt"

    import os

    filename = os.path.abspath(filename)
    if not os.path.exists(filename):  # 檢查檔案是否存在
        print("CWA_KEY 檔案不存在, 離開, 檔案 : " + filename)
        return ""

    print("讀取檔案 : " + filename)
    fo = open(filename, "r")
    cwa_key = fo.read()
    fo.close()

    length = len(cwa_key)
    if length != 40:
        print("CWA_KEY 錯誤, 離開")
        return ""
    return cwa_key


def get_weather_data():
    cwa_key = get_cwa_key()
    length = len(cwa_key)
    if length != 40:
        print("CWA_KEY 錯誤, 離開")
        return ""

    url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
    params = {
        "Authorization": cwa_key,
        "locationName": "新竹市",
    }

    response = requests.get(url, params=params)
    print(response.status_code)

    if response.status_code == 200:
        # print(response.text)
        data = json.loads(response.text)

        location = data["records"]["location"][0]["locationName"]

        weather_elements = data["records"]["location"][0]["weatherElement"]
        start_time = weather_elements[0]["time"][0]["startTime"]
        start_time_d = time.strftime("%m/%d")
        end_time = weather_elements[0]["time"][0]["endTime"]
        weather_stat = weather_elements[0]["time"][0]["parameter"]["parameterName"]  # 天氣狀況
        rain_pos = weather_elements[1]["time"][0]["parameter"]["parameterName"]  # 下雨機率
        min_tem = weather_elements[2]["time"][0]["parameter"]["parameterName"]  # 最低溫度
        comfort = weather_elements[3]["time"][0]["parameter"]["parameterName"]  # 舒適度
        max_tem = weather_elements[4]["time"][0]["parameter"]["parameterName"]  # 最高溫度
        # print(location, start_time_d, weather_stat, rain_pos, min_tem, comfort, max_tem)
        return location, start_time_d, weather_stat, rain_pos, min_tem, comfort, max_tem

        """
        print('地點 : ')
        print(location)
        print('預測時間啟始 : ')
        print(start_time_d)
        print('預測時間結束 : ')
        print(end_time)
        print('天氣現象 : ')
        print(weather_stat)
        print('降雨機率 : ')
        print(rain_pos)
        print('最低溫度 : ')
        print(min_tem)
        print('最高溫度 : ')
        print(max_tem)
        print('舒適度 : ')
        print(comfort)
        """

        line_notify(
            tuple(
                [
                    location,
                    start_time_d,
                    end_time,
                    weather_stat,
                    rain_pos,
                    min_tem,
                    comfort,
                    max_tem,
                ]
            )
        )

    else:
        print("error:cannot get data")
        return None


def get_line_key():
    filename = "D:/_git/vcs/_1.data/______test_files1/_key/line_key.txt"

    import os

    filename = os.path.abspath(filename)
    if not os.path.exists(filename):  # 檢查檔案是否存在
        print("LINE_KEY 檔案不存在, 離開, 檔案 : " + filename)
        return ""

    print("讀取檔案 : " + filename)
    fo = open(filename, "r")
    line_key = fo.read()
    fo.close()

    length = len(line_key)
    if length != 43:
        print("LINE_KEY 錯誤, 離開")
        return ""
    return line_key


def line_notify(data):
    line_key = get_line_key()
    length = len(line_key)
    if length != 43:
        print("LINE_KEY 錯誤, 離開")
        return ""

    token = line_key
    message = ""

    if len(data) == 0:
        message += "\n[Error] 無法取得天氣資訊"
    else:
        #    0         1              2             3     4    5       6
        # ('新竹市', '12/17', '陰時多雲短暫陣雨', '30', '21', '舒適', '24')
        message += f"\n今天{data[0]}的天氣: {data[2]}\n"
        message += f"溫度: {data[4]}°C - {data[6]}°C\n"
        message += f"降雨機率: {data[3]}%\n"
        message += f"舒適度: {data[5]}\n"

        if int(data[3]) > 70:
            message += "提醒您，今天很有可能會下雨，出門記得帶把傘哦!\n"
        elif int(data[6]) > 33:
            message += "提醒您，今天很熱，外出要小心中暑哦~\n"
        elif int(data[4]) < 10:
            message += "提醒您，今天很冷，記得穿暖一點再出門哦~\n"

        message += f"時間: {data[1]} ~ {data[2]}"

    # line notify所需資料
    
    line_data = {"message": message}
    # LINE 送出訊息
    print("LINE 送出訊息")
    print(message)


weather_data = get_weather_data()
print(weather_data)

line_notify(weather_data)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
import requests
try:
    import xml.etree.cElementTree as et
except ImportError:
    import xml.etree.ElementTree as et

cwa_key = get_cwa_key()
length = len(cwa_key)
if length != 40:
    print('CWA_KEY 錯誤, 離開')
    sys.exit()

url = "https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001"
params = {
    "Authorization": cwa_key,
    "locationName": "新竹市",
}

doc_name = "F-C0032-001"

#response = requests.get(url, params=params)
#print(response.status_code)

api_link = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s" % (doc_name, cwa_key)
report = requests.get(api_link).text
print(report)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print('下載氣象局資料')

import zipfile
import urllib.request

cwa_key = get_cwa_key()
length = len(cwa_key)
if length != 40:
    print('CWA_KEY 錯誤, 離開')
    sys.exit()

#doc_name = 'F-A0012-001'
#res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s&format=XML" % (doc_name, cwa_key)
doc_name = 'F-D0047-093'
res = "https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/%s?Authorization=%s" % (doc_name, cwa_key)

urllib.request.urlretrieve(res,"F-D0047-093.zip")
f=zipfile.ZipFile('F-D0047-093.zip')

for filename in ['63_72hr_CH.xml', '63_72hr_EN.xml']:
    try:
        data = f.read(filename).decode('utf8')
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



