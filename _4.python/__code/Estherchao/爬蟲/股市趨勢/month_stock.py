import requests
import json
import pandas as pd

print("------------------------------------------------------------")  # 60個

url = "https://mis.twse.com.tw/stock/assets/index-DiSnUU2W.js"

text = requests.get(url).text

print("jpg" in text)
print("png" in text)
print("webp" in text)

print("------------------------------------------------------------")  # 60個


print("BeautifulSoup 測試 42")

print("臺灣證交所本國上市證券")
# 查詢台灣證交所本國上市證券國際證券辨識號碼一覽表
# https://isin.twse.com.tw/isin/C_public.jsp?strMode=2


# 讀取本地檔案
html_filename = "data/C_public.htm"

df = pd.read_html(html_filename, header=0, encoding="big5")
# 無法整個html資料, 資料很多, 但是df只能讀到 291 X 7 ??
# df 是 <class 'list'>

"""
# NG, 無法直接讀取, 但是可以網頁瀏覽
url = "https://isin.twse.com.tw/isin/C_public.jsp?strMode=2"
df = pd.read_html(url, header=0,)
"""

print("type :", type(df))
print("len  :", len(df))

print(df)

print("------------------------------")  # 30個

# 選取資料內 "產業別" >0 的資料
newdf = df[0][df[0]["產業別"] > "0"]  # 產業別資料大於0

print("newdf :", newdf)

# 刪除不需要的欄位
# del newdf["國際證券辨識號碼(ISIN Code)"], newdf["CFICode"], newdf["備註"]
del newdf["CFICode"], newdf["備註"]  # 刪除兩個不需要欄位

print("newdf :", newdf)

df2 = newdf["有價證券代號及名稱"].str.split(" ", expand=True)  # 分成兩個欄位回存
print("df2 :", df2)

df2 = df2.reset_index(drop=True)  # 重設索引值
newdf = newdf.reset_index(drop=True)  # 重設索引值

print("df2 :", df2)

for i in df2.index:
    if " " in df2.iat[i, 0]:  # 將有價證券代號及名稱
        df2.iat[i, 1] = df2.iat[i, 0].split(" ")[1]  # 欄位資料內容分割為2，回存df2物件中。
        df2.iat[i, 0] = df2.iat[i, 0].split(" ")[0]  # 回存df2物件中。

newdf = df2.join(newdf)  # 將df2合併到newdf物件
newdf = newdf.rename(columns={0: "股票代號", 1: "股票名稱"})  # 修改欄位名稱
del newdf["有價證券代號及名稱"]  # 將"有價證券代號及名稱"欄位刪除

filename = "tmp_stock_222.xlsx"
newdf.to_excel(filename, sheet_name="Sheet1", index=False)  # df 轉 excel

print("已存檔到 :", filename)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


"""
臺灣證券交易所 取得股票資料
1. 先到首頁 F12→Network→Fetch/XHR→找到API網址→直接抓API
2. https://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch=tse_2330.tw&json=1&delay=0&_=1796630896733&lang=zh_tw
3. 分析URL
"""
url = "https://mis.twse.com.tw/stock/api/getStockInfo.jsp"

params = {
    "ex_ch": "tse_2330.tw",  # 交易所_股票代號.市場, 上市(TSE)
    "json": "1",  # 請回傳JSON格式
    "delay": "0",  # 即時資料
    "lang": "zh_tw",
}

# ex_ch=tse_0050.tw

print("------------------------------")  # 30個

r = requests.get(url, params=params)
print(r.text)

print("------------------------------")  # 30個

data = requests.get(url, params=params).json()
print(type(data))
print("全部")
print(data)
print("---------------")  # 15個
print("msgArray")
print(data["msgArray"])
print("---------------")  # 15個
print("referer")
print(data["referer"])
print("---------------")  # 15個
print("queryTime")
print(data["queryTime"])

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("抓取網頁 分析 12")

url = "https://mis.twse.com.tw/stock/index?lang=zhHant"

html_data = requests.get(url)
html_data.encoding = "utf8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")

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

url = "https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?date=20230519&stockNo=0056&response=json&_=1689749700657"
response = requests.get(url)

# print(response.text)
js_data = json.loads(response.text)
data0 = js_data["data"]
fields0 = js_data["fields"]
# print(js_data)
print(type(data0))

# 將資料轉成dataframe export to csv
# use Pandas
df = pd.DataFrame(data0, columns=fields0)
print(type(df))


# 轉成csv檔
df.to_csv("tmp_5_month_stock.csv", encoding="utf-8-sig")
# 轉成xlsx檔
df.to_excel("tmp_5_month_stock.xlsx")
# 轉成html檔
df.to_html("tmp_5_month_stock.html")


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
