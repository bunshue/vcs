"""
TWSE 臺灣證券交易所
https://www.twse.com.tw

"""

import os
import re
import sys
import json
import time
import datetime
import requests
import pandas as pd
from bs4 import BeautifulSoup

print("------------------------------------------------------------")  # 60個

url = "https://mis.twse.com.tw/stock/assets/index-DrJNZdOf.js"

text = requests.get(url).text

print("jpg" in text)
print("png" in text)
print("webp" in text)

print("------------------------------------------------------------")  # 60個

print("臺灣證交所本國上市證券")
# 本國上市證券國際證券辨識號碼一覽表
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

html_data = requests.get(url, params=params)
print("網頁程式碼：%s" % (html_data.text))

print("------------------------------")  # 30個

html_data = requests.get(url, params=params).json()  # html_data轉成json格式
print(type(html_data))

print("全部")
print(html_data)

print("---------------")  # 15個

print("msgArray")
print(html_data["msgArray"])
cc = html_data["msgArray"]
print(type(cc))
print(len(cc))
cc = html_data["msgArray"][0]
print(type(cc))
print(len(cc))
print(html_data["msgArray"][0]["n"])
print(html_data["msgArray"][0]["nf"])
print(html_data["msgArray"][0]["trade"])

print("---------------")  # 15個

print("queryTime")
print(html_data["queryTime"])
print(html_data["queryTime"]["sysDate"])
print(html_data["queryTime"]["sysTime"])

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("抓取網頁 分析 12")

url = "https://mis.twse.com.tw/stock/index?lang=zhHant"

html_data = requests.get(url)
html_data.encoding = "utf8"

print("網頁程式碼：%s" % (html_data.text))

soup = BeautifulSoup(html_data.text, "lxml")
print(soup.prettify())  # 把排版後的 html 印出來

img = soup.find("img")
"""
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
"""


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
"""
MOPS公開資訊觀測站
https://mops.twse.com.tw/mops/web/index
"""

from fake_useragent import UserAgent
from io import StringIO

def get_monthly_report(s_type, year, month, delay=5):
    print("type :", s_type)
    print("年 :", year)
    print("月 :", month)
    if year > 1990:
        year -= 1911
    URL = "https://mops.twse.com.tw/nas/t21/{}/"
    print(URL)
    stock_type = ["sii", "otc", "rotc"]
    URL = URL.format(stock_type[s_type])
    url = URL + "t21sc03_{0}_{1}.html".format(str(year), str(month))
    ua = UserAgent()
    user_agent = ua.random
    headers = {"User-Agent": user_agent}
    print(url)
    r = requests.get(url, headers=headers)
    r.encoding = "big5"
    dfs = pd.read_html(StringIO(r.text), encoding="big5")
    items = []
    for item in dfs:
        if item.shape[1] <= 11 and item.shape[1] >= 10:
            items.append(item)
    df = pd.concat(items)
    if "levels" in dir(df.columns):
        df.columns = df.columns.get_level_values(1)
    df["當月營收"] = pd.to_numeric(df["當月營收"], "coerce")
    df = df[~df["當月營收"].isnull()]
    df = df[df["公司代號"] != "合計"]
    time.sleep(delay)

    return df

df = get_monthly_report(0, 109, 1)
print(df.shape)
print(df.head())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
公開資訊觀測站
https://mops.twse.com.tw/mops/web/index
"""

from fake_useragent import UserAgent
from io import StringIO


def get_monthly_report(s_type, year, month, delay=5):
    if year > 1990:
        year -= 1911
    URL = "https://mops.twse.com.tw/nas/t21/{}/"
    stock_type = ["sii", "otc", "rotc"]
    URL = URL.format(stock_type[s_type])
    url = URL + "t21sc03_{0}_{1}.html".format(str(year), str(month))
    ua = UserAgent()
    user_agent = ua.random
    headers = {"User-Agent": user_agent}
    r = requests.get(url, headers=headers)
    r.encoding = "big5"
    dfs = pd.read_html(StringIO(r.text), encoding="big5")
    items = []
    for item in dfs:
        if item.shape[1] <= 11 and item.shape[1] >= 10:
            items.append(item)
    df = pd.concat(items)
    if "levels" in dir(df.columns):
        df.columns = df.columns.get_level_values(1)
    df["當月營收"] = pd.to_numeric(df["當月營收"], "coerce")
    df = df[~df["當月營收"].isnull()]
    df = df[df["公司代號"] != "合計"]
    time.sleep(delay)

    return df


data = []
now = datetime.datetime.now()
year = now.year
month = now.month - 1
if month == 0:
    month = 12
    year -= 1

for i in range(12):
    print("爬取月營收的月份: ", year, "/", month)
    try:
        key = "%d-%d-01" % (year, month)
        m_df = get_monthly_report(0, year, month)
        m_df.index = m_df["公司代號"]
        item_df = pd.DataFrame({key: m_df["當月營收"]}).transpose()
        data.append(item_df)
    except Exception:
        print("錯誤: 月營收資料爬取錯誤...")
    month -= 1
    if month == 0:
        month = 12
        year -= 1
    time.sleep(10)

df = pd.concat(data)
df.index = pd.to_datetime(df.index)
df = df.sort_index()
print(df.head())
df.to_csv("tmp_monthlysales.csv")

print("------------------------------")  # 30個

df = pd.read_csv("tmp_monthlysales.csv", index_col=0)
df.index = pd.to_datetime(df.index)
print(df["2330"])
df["2330"].plot(kind="line", title="台積電月營收")

print("------------------------------")  # 30個

df = pd.read_csv("tmp_monthlysales.csv", index_col=0)
df.index = pd.to_datetime(df.index)
tsmc = df["2330"]
print(tsmc / tsmc.shift() - 1)
(tsmc / tsmc.shift() - 1).plot(kind="line", title="台積電營收成長率")

print("------------------------------")  # 30個

df = pd.read_csv("tmp_monthlysales.csv", index_col=0)
df.index = pd.to_datetime(df.index)

df1 = df.iloc[-3:].mean() > df.iloc[-12:].mean()
print(df1[df1 == True].index)
print("------------------------------")
df2 = df.rolling(window=3, min_periods=2).mean()
df2 = (df2 > df2.shift()).iloc[-6:].sum()
print(df2[df2 == 6].head())
print("------------------------------")
df3 = df.iloc[-1] == df.iloc[-12:].max()
print(df3[df3 == True].index)
print("------------------------------")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = "https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?date=20230519&stockNo=0056&response=json&_=1689749700657"
html_data = requests.get(url)

print("網頁程式碼：%s" % (html_data.text))

js_data = json.loads(html_data.text)

# print(js_data)
print("stat :", js_data["stat"])
print("date :", js_data["date"])
print("title :", js_data["title"])

print("欄位 :", js_data["fields"])

length = len(js_data["data"])
for i in range(length):
    print(js_data["data"][i])

data0 = js_data["data"]
fields0 = js_data["fields"]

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

from fake_useragent import UserAgent
import socket
import random
 
socket.setdefaulttimeout(10) 

data =[]
ua = UserAgent()

pf = pd.read_csv('../../py-proxy/proxyIP.csv')
proxyIps = pf['proxyIP']
count = 0
for proxyIp in range(2):
    try:
        #隨機取得IP
        proxyIp = random.choice(proxyIps)
        print(proxyIp)
        # proxy ip 替換

        for m in range(1,13):
            
            url =  "https://www.twse.com.tw/rwd/zh/afterTrading/STOCK_DAY?date=2022{:02d}01&stockNo=0056&response=json&_=1689749700657".format(m)
            #格式化字符函數 str.format()，透過 {} 和 format 來代替 %運算符號
            #  The format specification can be written after : in {}.
            # print(url)
                    
            headers = {
            "Content-Type" : "application/json/json;charset=UTF-8",
            "X-Application-Context": "application:production",
            "Accept-Encoding": "gzip, deflate, br", 
            "Accept-Language": "zh-TW,zh;q=0.9", 
            "User-Agent": ua.random
            }
            response = requests.get(url,headers=headers,proxies={'https':proxyIp ,'https': proxyIp})
            print(response``.request.headers)

            js_data = json.loads(response.text)
            # print(js_data)
            stock = js_data["data"]
            fields0 = js_data["fields"]
            # detail = stock[日期][項目]
            print(stock[0])

            N = len(stock)
            for i in range(0,N-1):
                date = stock[i][0]
                trading_volume = stock[i][1] #成交股數 Trading Volume 
                transaction= stock[i][2]
                opening_price= stock[i][3]
                highest_price= stock[i][4]
                lowest_price= stock[i][5]
                closing_price= stock[i][6]
                change= stock[i][7]
                NT= stock[i][8] #成交筆數 (Number of Transactions)
                data.append([date,trading_volume,transaction,opening_price,highest_price,lowest_price,closing_price,change,NT])

        
            # print(type(stock))
        # print(type(data),type(fields0))
        # print(data)
        # # 將資料轉成dataframe export to csv
        # # # use Pandas
        year_df = pd.DataFrame(data,columns=fields0)
        print("2022 stock df")
        # 轉成csv檔
        os.makedirs('./2022',exist_ok=True)
        year_df.to_csv("./2022/2022_year_stock.csv",encoding="utf-8-sig")
        p = pd.read_csv('./2022/2022_year_stock.csv')  
        # print(p)

    except:
        print("ERROR")


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import sqlite3

db_filename = 'D:/_git/vcs/_big_files/data.sqlite3'


def str_to_num(s, c_type):
    # 將字串 s 移除逗點與句點後轉為 float/int
    # 若非 float 或 int 則不處理, 直接回傳
    if c_type not in ['float', 'int']:
        return s
    s = s.replace(',', '')
    try:
        if c_type == 'int':
            return int(s)
        else:  # c_type == 'float':
            return float(s)
    except:  # 轉換失敗則回傳 -1
        return -1


def crawl_price(date):
    # 將 datetime 物件字串化為 YYYYMMDD 格式
    datestr = date.strftime('%Y%m%d')

    # 從證交所網站上獲取指定日期的所有個股資訊
    resp = requests.get('http://www.twse.com.tw/exchangeReport/MI_INDEX?response=json&date='
                         + datestr + '&type=ALLBUT0999')
    data = resp.json()
    if 'data5' not in data:  # 當天沒有資料, 可能為假日
        return None

    # 欄位定義：
    # ['證券代號', '日期(新增)', '成交股數', '成交筆數', '成交金額', '開盤價', '最高價', '最低價', '收盤價', '漲跌價差',
    #  '最後揭示買價', '最後揭示買量', '最後揭示賣價', '最後揭示賣量', '本益比']
    types = ['text', 'datetime', 'int', 'int', 'int', 'float', 'float', 'float', 'float', 'float',
             'float', 'int', 'float', 'int', 'float']

    prices = []
    for item in data['data5']:
        if item[2] == '0':  # 忽略成交股數為 0 的資料列
            continue
        # 第 2 欄 (證券名稱) 及第 10 欄 ('漲跌(+/-)', 為 HTML 碼) 不需要, 故移除之
        filtered = item[:1] + item[2:9] + item[10:]
        # 插入日期欄位到第 2 欄
        filtered = filtered[:1] + [date.strftime('%Y-%m-%d')] + filtered[1:]
        prices.append([str_to_num(s, types[i]) for i, s in enumerate(filtered)])

    return prices


def bulk_insert(fname, bulk_data):
    conn = sqlite3.connect(fname)
    c = conn.cursor()
    c.execute('BEGIN TRANSACTION')
    for d in bulk_data:
        values = ["'" + str(e) + "'" for e in d]
        cmd = 'INSERT OR REPLACE INTO daily_price VALUES({})'.format(','.join(values))
        #print(cmd)
        c.execute(cmd)
    c.execute('COMMIT')
    conn.close()


def get_date_range_from_db(fname):
    conn = sqlite3.connect(fname)
    c = conn.cursor()
    c.execute('select * from daily_price order by 日期 ASC LIMIT 1;')
    date_from = datetime.datetime.strptime(list(c)[0][1], '%Y-%m-%d')
    c.execute('select * from daily_price order by 日期 DESC LIMIT 1;')
    date_to = datetime.datetime.strptime(list(c)[0][1], '%Y-%m-%d')
    conn.close()
    return date_from, date_to


def update_db(date_from, date_to):
    print('更新資料: {} 到 {}'.format(date_from.strftime('%Y-%m-%d'), date_to.strftime('%Y-%m-%d')))
    current = date_from
    while current <= date_to:
        prices = crawl_price(current)
        if prices:
            bulk_insert(db_filename, prices)
            print(current.strftime('%Y-%m-%d'), '... 成功')
        else:
            print(current.strftime('%Y-%m-%d'), '... 失敗 (可能為假日)')
        current += datetime.timedelta(days=1)
        time.sleep(3)  # 放慢爬蟲速度


db_from, db_to = get_date_range_from_db(db_filename)
print('資料庫日期: {} 到 {}'.format(db_from.strftime('%Y-%m-%d'), db_to.strftime('%Y-%m-%d')))
#date_from = db_to + datetime.timedelta(days=1)
#date_to = datetime.datetime.today()
#update_db(date_from, date_to)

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
