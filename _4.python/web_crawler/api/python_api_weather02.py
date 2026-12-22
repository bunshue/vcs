import os
import sys
import requests
import pandas as pd
from bs4 import BeautifulSoup

# openweathermap_key.txt

API_KEY = "xxxx"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

city = "Hsinchu"
request_url = f"{BASE_URL}?appid={API_KEY}&q={city}"
response = requests.get(request_url)

# print(response.text)
# print(response.status_code)

if response.status_code == 200:
    data = response.json()
    print(data)

    weather = data["weather"][0]["description"]
    temperature = round(data["main"]["temp"] - 273.15, 2)

    print("天氣 :", weather)
    print("溫度 :", temperature, " 度C")

    print("main :", data["weather"][0]["main"])
    print("main :", data["weather"][0]["description"])
    print("temp :", data["main"]["temp"])
    print("feels_like :", data["main"]["feels_like"])
    print("min :", data["main"]["temp_min"])
    print("max :", data["main"]["temp_max"])
    print("pressure :", data["main"]["pressure"])
    print("humidity :", data["main"]["humidity"])
    print("max :", data["main"]["temp_max"])
    print("max :", data["main"]["temp_max"])
else:
    print("找不到資料")


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

csv_filename = "tmp_district.csv"


def get_city_data(town1, town2):
    print("get_city_data :", town1, town2)
    # 檢查是否有鄉鎮市區代碼檔
    if not os.path.isfile(csv_filename):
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

    if len(dfs) > 0:  # 區鄉鎮名稱存在
        town_no = str(dfs.iloc[0, 1])
        url = (
            "https://www.cwb.gov.tw/V8/C/W/Town/MOD/3hr/" + town_no + "_3hr_PC.html"
        )  # 三日預報網頁
        res = requests.get(url)
        res.encoding = "utf-8"
        soup = BeautifulSoup(res.text, "lxml")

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
        # return df1.to_json(orient='records', force_ascii=False)
        return
    else:
        print("無此鄉鎮市區名稱")
        return


town1 = "台北市"
town2 = "文山區"
get_city_data(town1, town2)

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
