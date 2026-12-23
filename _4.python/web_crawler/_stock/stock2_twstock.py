"""
Python 測試 FinMind

抓台股首選 —— 使用 FinMind（台灣團隊開發，免申請 Key）
這是台灣金融資料開源團隊做的，直接對接台灣證交所，抓台股快又穩定，絕對不會有退市或時區錯誤。

pip install finmind

print("------------------------------------------------------------")  # 60個
Python 測試 twse

公開資訊觀測站
https://mops.twse.com.tw/mops/
https://mops.twse.com.tw/mops/#/web/home
"""
print("------------------------------------------------------------")  # 60個

# 共同
import os
import sys
import time
import math
import random
import datetime
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import csv
import json
import requests

from io import StringIO
from bs4 import BeautifulSoup

import mplfinance as mpf

font_filename = "D:/_git/vcs/_1.data/______test_files1/_font/msch.ttf"
# 設定中文字型及負號正確顯示
# 設定中文字型檔
plt.rcParams["font.sans-serif"] = "Microsoft JhengHei"  # 將字體換成 Microsoft JhengHei
# 設定負號
plt.rcParams["axes.unicode_minus"] = False  # 讓負號可正常顯示
plt.rcParams["font.size"] = 12  # 設定字型大小

print("------------------------------------------------------------")  # 60個
print(time.ctime())
print("------------------------------------------------------------")  # 60個


def show():
    plt.show()
    pass


stock_id1 = "2330"  # 2330台積電
stock_id2 = "2317"  # 2317鴻海
stock_id3 = "6869"  # 6869雲豹能源


def get_csv_file_from_website(url):
    print("將網頁上的檔案存成本地檔案 csv / jpg / png / htm")
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    response = requests.get(url)  # 使用 GET 對檔案連結發出請求
    # response.encoding = "big5"
    response.raise_for_status()
    print(response.status_code)
    print(response.headers.get("Content-Type"))
    content_type = response.headers.get("Content-Type", "")
    if "html" in content_type.lower():
        print("警告：下載到的是 HTML 網頁，不是資料檔")
        print(response.text[:500])
    elif "json" in content_type.lower():
        print("取出路徑中的檔案名稱 :", os.path.basename(url))
        if ".json" in os.path.basename(url):
            filename = "tmp_" + os.path.basename(url)
        else:
            filename = "tmp_json_file.json"
        with open(filename, "wb") as f:
            f.write(response.content)  # 將response.content二進位內容寫入檔案
        print("存檔檔案 :", filename)
    elif "csv" in content_type.lower():
        print("取出路徑中的檔案名稱 :", os.path.basename(url))
        if ".csv" in os.path.basename(url):
            filename = "tmp_" + os.path.basename(url)
        else:
            filename = "tmp_csv_file.csv"
        with open(filename, "wb") as f:
            f.write(response.content)  # 將response.content二進位內容寫入檔案
        print("存檔檔案 :", filename)


url = "https://dts.twse.com.tw/opendata/t187ap03_L.csv"
# get_csv_file_from_website(url)

import twstock

print("------------------------------------------------------------")  # 60個
print("使用 FinMind ST")
print("------------------------------------------------------------")  # 60個

from FinMind.data import DataLoader

api = DataLoader()

cc = help(api.taiwan_stock_dividend_result)
# print(cc)

"""
★ 台股總覽 TaiwanStockInfo
這張資料表主要是列出台灣所有，上市、上櫃、興櫃，的股票名稱，代碼和產業類別！
資料更新時間 每天 1:30，實際更新時間以 API 資料為主
"""

"""
api = DataLoader()
# api.login_by_token(api_token="token")
df = api.taiwan_stock_info()
print("台股總覽 TaiwanStockInfo")
print(df)
"""

"""
★ 台股總覽(含權證) TaiwanStockInfoWithWarrant
這張資料表主要是列出台灣所有，上市、上櫃、興櫃，的股票、權證名稱，代碼和產業類別！
資料量超過 5 萬筆
資料更新時間 每天 1:30，實際更新時間以 API 資料為主
"""
"""
api = DataLoader()
# api.login_by_token(api_token="token")
df = api.taiwan_stock_info_with_warrant()

print("台股總覽(含權證) TaiwanStockInfoWithWarrant")
print(df)
"""

"""
★ 台股交易日 TaiwanStockTradingDate
提供台股交易日。
資料更新時間-星期一至五 18:00，實際更新時間以 API 資料為主。
"""

"""
url = "https://api.finmindtrade.com/api/v4/data"
token = "" # 參考登入，獲取金鑰
headers = {"Authorization": f"Bearer {token}"}
parameter = {
    "dataset": "TaiwanStockTradingDate",
}
resp = requests.get(url, headers=headers, params=parameter)
data = resp.json()  # 把JSON字串解析成Python物件 ~~ data = json.loads(resp.text)
data = pd.DataFrame(data["data"])
print(data)
"""

print("------------------------------")  # 30個

"""
★ 股價日成交資訊 TaiwanStockPrice
提供台股，上市、上櫃、興櫃，的股票日成交資訊！
"""
"""
api = DataLoader()
# api.login_by_token(api_token="token")
df = api.taiwan_stock_daily(
    stock_id="2330",
    start_date="2026-09-01",
    end_date="2026-10-01"
)
print("股價")
print(df)

print("------------------------------")  # 30個

★ 除權息, 一次只能查一天
div_df = api.taiwan_stock_dividend_result(
    stock_id="2330",
    start_date="2026-09-01"
)
print("除權息")
print(div_df)
print(div_df.columns)

print("檢視前幾行\n", div_df.head())
"""

import FinMind

print(FinMind.__file__)
print(FinMind.__version__)
print(dir(FinMind))
print(dir(FinMind.data))

print("------------------------------------------------------------")  # 60個


def get_stock_data(stock_id, start_date, end_date):
    # 取得網站資料, 日線資料
    dl = DataLoader()  # 初始化資料載入器
    df = dl.taiwan_stock_daily(
        stock_id=stock_id, start_date=start_date, end_date=end_date
    )  # 稍微拉長時間，畫均線才不會斷掉
    return df


"""
# 即時讀取網路資料
print("抓取台積電 (2330) 2026年8月到10月的日線資料")
start_date = "2026-08-01"
end_date = "2026-11-01"
stock_id = "2330"  # 2330台積電
df = get_stock_data(stock_id, start_date, end_date)
# 存檔
print("存檔, df轉pickle")
df.to_pickle("tmp_finmind_data1.pkl")
"""
# 讀取pickle檔案資料
df1 = pd.read_pickle("tmp_finmind_data1.pkl")
# print("比較df df1是否相同", df.equals(df1))
df = df1.tail(30)

# 取得資料內容
print("列印取得的日線資料, 前5筆")
print(df)

# print("檢視前幾行\n", df.head())
print("df的形狀 : ", df.shape)
print("df的欄位 : ", df.columns.tolist())

print("------------------------------")  # 30個

print("撈出一部分資料")

start_date = "2026-10-01"
end_date = "2026-10-05"
print(df["date"].shape)

new_df = (df["date"] >= start_date) & (df["date"] <= end_date)
print("new_df的形狀 : ", new_df.shape)

df1 = df.loc[new_df]

print(df1)

print("------------------------------")  # 30個

# df的10個欄位
# “日期”  、“股票代碼”、“成交股數”、“成交金額”、“開盤價”、
# “最高價”、“最低價”  、“收盤價”  、 "漲跌價差”、“成交筆數”
"""
個股日收盤行情（Daily Stock Trading Quotes）標準資料格式
date            （日期）    ：交易當天的日期（在台股資料中，通常呈現為民國紀年如 112/10/24 或西元紀年 20231024）。
stock_id        （證券代號）：股票的四碼或六碼代號
Trading_Volume  （成交股數）：當天這檔股票總共成交了多少股（注意：台股 1 張 = 1,000 股）。
Trading_money   （成交金額）：當天總成交的累計新台幣金額。
open            （開盤價）  ：當天早上 9:00 開盤的第一筆成交價格。
max             （最高價）  ：當天盤中成交的最高價格。
min             （最低價）  ：當天盤中成交的最低價格。
close           （收盤價）  ：當天下午 1:30 收盤時的最後一筆成交價格。
spread          （漲跌價差）：當天收盤價與前一個交易日收盤價的差額（有正負號或由其他欄位標示漲跌）。
Trading_turnover（成交筆數）：當天這檔股票總共撮合成功了多少筆交易。
"""
day = df["date"].astype(str)  # 日期
stock_id = df["stock_id"].astype(str)  # 股票代碼
volume = df["Trading_Volume"].astype(float)  # 成交量（Trading_Volume）, 成交股數
money = df["Trading_money"].astype(float)  # 成交金額（Trading_money）
_open = df["open"].astype(float)  # 開盤價 Open
_max = df["max"].astype(float)  # 最高價 High
_min = df["min"].astype(float)  # 最低價 Low
close = df["close"].astype(float)  # 收盤價 Close
spread = df["spread"].astype(float)  # 買賣價差（Spread）
turnover = df["Trading_turnover"].astype(float)  # 交易筆數（Trading_turnover）

df["ma5"] = df["close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["ma20"] = df["close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["ma60"] = df["close"].rolling(window=60).mean()  # 移動平均線 (MA60) 連同過去N點平均

_ma5 = df["ma5"].astype(float)  # 開盤價 Open
_ma20 = df["ma20"].astype(float)  # 開盤價 Open

M, N = df.shape

plt.figure(figsize=(12, 14))

plt.subplot(311)
plt.plot(day, _open, "s-", color="r", label="開盤價  Open Price")
plt.plot(day, close, "s-", color="g", label="收盤價 Close Price")
plt.plot(day, _max, "s", color="r", label="最高價 Max")
plt.plot(day, _min, "s", color="g", label="最低價 Min")
plt.xticks(range(M), df["date"], rotation=30)

plt.subplot(312)
plt.plot(day, _ma5, "s-", color="r", label="週線MA5")
plt.plot(day, _ma20, "s-", color="g", label="月線MA20")
plt.xticks(range(M), df["date"], rotation=30)

plt.subplot(313)  # 畫成交量
plt.bar(range(M), df["Trading_Volume"] / 1000, facecolor="#99ccff")

plt.ylabel("成交量(張)")
plt.xticks(range(M), df["date"], rotation=30)

show()

plt.figure(figsize=(10, 8))
plt.plot(day, _open, "s-", color="r", label="開盤價  Open Price")
plt.plot(day, close, "s-", color="g", label="收盤價 Close Price")
# plt.plot(day, _max, "s", color="r", label="最高價 Max")
# plt.plot(day, _min, "s", color="g", label="最低價 Min")

print("df之大小")
M, N = df.shape
print(df.shape)
print("df之大小", M, "X", N)
for idx in range(M):
    y_max = df["max"].iloc[idx]
    y_min = df["min"].iloc[idx]
    plt.plot([idx, idx], [y_max, y_min], color="cyan", linewidth=1.5, zorder=5)
    # print(idx, y_max, y_min)
    plt.scatter(idx, y_max, color="r", marker="^", s=40, zorder=5)
    plt.scatter(idx, y_min, color="g", marker="v", s=40, zorder=5)

plt.legend(loc="best")
plt.xlabel("日期")
plt.ylabel("股價 (元)")
plt.title("歷史走勢圖")
plt.xticks(rotation=30)

show()

print("------------------------------------------------------------")  # 60個

# ==========================================
# 步驟 2：數據分析 (資料處理與計算)
# ==========================================

# 轉換欄位名稱以符合 mplfinance 的標準格式 (大小寫需相符)
# 自動偵測並轉換欄位名稱 (相容 FinMind 不同版本的欄位名)
# "date"改"Date", "open"改"Open", "max"改"High", "min"改"Low", "close"改"Close"

print("修改前 df的欄位 : ", df.columns.tolist())

rename_dict = {
    "date": "Date",
    "open": "Open",
    "max": "High",
    "min": "Low",
    "close": "Close",
}

# 判斷成交量欄位到底是叫 Trading_Volume 還是 volume
if "Trading_Volume" in df.columns:
    print("xxxxx111")
    rename_dict["Trading_Volume"] = "Volume"  # "Trading_Volume"改"Volume"
elif "volume" in df.columns:
    print("xxxxx222")
    rename_dict["volume"] = "Volume"  # "volume"改"Volume"

df = df.rename(columns=rename_dict)  # df修改欄位名稱

# 新增拷貝欄位資料
df["date"] = df["Date"]

print("修改後 df的欄位 : ", df.columns.tolist())

print("------------------------------")  # 30個

print("aaaa")
print("檢視前幾行\n", df.head())

# 2. 將 Date 轉為時間格式，並設定為索引 (Index)
df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)

print("bbbb")
print("檢視前幾行\n", df.head())

print("--- 最新 5 筆數據 ---")
print(df[["Open", "High", "Low", "Close"]].tail())

# 3. 計算均線與漲跌幅

"""
# MA5（5日均線）與 MA20（20日均線，俗稱月線）是股市技術分析中最常用的移動平均線（Moving Average）組合，
# 分別代表短期與中短期的市場平均成本 與強弱趨勢

• MA5（5日均線 / 週線）：
	• 定義：過去 5 個交易日收盤價的平均值，代表市場「近一週」的短線平均成本。
	• 特點：對價格變化最敏感、貼近盤面，適合觀察短線動能與攻擊力道，但雜訊較多。
• MA20（20日均線 / 月線）：
	• 定義：過去 20 個交易日收盤價的平均值，代表市場「近一個月」的中短期平均成本。
	• 特點：相對平滑，能過濾掉短期的上下震盪，常用來判斷中短期趨勢是否維持健康。
"""
df["MA5"] = df["Close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["MA20"] = df["Close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["MA60"] = df["Close"].rolling(window=60).mean()  # 移動平均線 (MA60) 連同過去N點平均

df["Daily_Return"] = df["Close"].pct_change()  # 每日漲跌幅, pct_change() : 與前項差的百分比

print("------------------------------")  # 30個

print("計算每日漲跌幅 PCT")
my_pct = []  # pct
my_pct.append(0)
M, N = df.shape
for idx in range(M):
    if idx > 0:
        dd = df["Close"].iloc[idx] - df["Close"].iloc[idx - 1]
        pp = dd / df["Close"].iloc[idx]
        print(idx, df["Close"].iloc[idx], dd, pp)
        my_pct.append(pp)

# 將pct塞回 DataFrame 中，方便繪圖
df["PCT"] = my_pct

print("------------------------------")  # 30個

# 畫週線MA5, 月線MA20

df["ma5"] = df["Close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["ma20"] = df["Close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["ma60"] = df["Close"].rolling(window=60).mean()  # 移動平均線 (MA60) 連同過去N點平均

df["daily_return"] = df["Close"].pct_change()  # 每日漲跌幅, pct_change() : 與前項差的百分比

_daily_return = df["daily_return"].astype(float)  # 每日漲跌幅, 後來沒用到, 或許是 PCT

print("------------------------------")  # 30個

print("--- 最新 5 筆數據分析結果 (含均線與漲跌幅) ---")
# print(df[["Open", "High", "Low", "Close", "MA5", "MA20", "Daily_Return"]].tail())
# print(df[["Open", "High", "Low", "Close", "MA5", "MA20", "Daily_Return"]])
print(df[["Open", "High", "Low", "Close", "MA5", "MA20", "Daily_Return", "PCT"]])

# K線圖（Candlestick chart，又稱蠟燭線或陰陽燭）
# 是用來記錄與反應金融商品（如股票、期貨、外匯或加密貨幣）在特定時間內價格變動的技術分析圖表。

# ==========================================
# 步驟 3：繪製 K 線圖
# ==========================================
# 設定 K 線圖的顏色風格 (binance 風格：綠漲紅跌，符合台灣習慣需特別設定)
# 台灣習慣：紅漲綠跌

# 1. 先設定台灣習慣的紅漲綠跌
my_color = mpf.make_marketcolors(
    up="red",  # 上漲為紅
    down="green",  # 下跌為綠
    edge="inherit",
    wick="inherit",
    volume="inherit",
)

# 2. 【核心修正】在 make_mpf_style 中直接指定內建中文字型！
# 這裡我們傳入一個字型清單，讓系統去抓微軟正黑體

# 僅有 marketcolors
# my_style = mpf.make_mpf_style(marketcolors=my_color, gridstyle="--")

# marketcolors + font
my_style = mpf.make_mpf_style(
    marketcolors=my_color,
    gridstyle="--",
    rc={"font.family": ["Microsoft JhengHei", "Arial Unicode MS", "sans-serif"]},
)

# 繪製 K 線圖 (包含 5日/20日均線 與 下方的成交量) + 中文
mpf.plot(
    df,
    type="candle",  # 類型為 K 線圖 (Candlestick)
    mav=(5, 20),  # 自動加上 5日、20日 移動平均線
    volume=True,  # 顯示成交量
    style=my_style,  # 套用台灣紅綠燈顏色 # 套用包含字型設定的樣式
    title="歷史走勢圖",
    ylabel="股價 (元)",
    ylabel_lower="成交量",
)

print("------------------------------------------------------------")  # 60個

# 自動標記買賣訊號程式碼

"""
# 即時讀取網路資料
print("抓取2026年8月到10月的日線資料")
start_date = "2026-08-01"
end_date = "2026-11-01"
stock_id = "2330"  # 2330台積電
df = get_stock_data(stock_id, start_date, end_date)
"""
# 讀取pickle檔案資料
df1 = pd.read_pickle("tmp_finmind_data1.pkl")
# print("比較df df1是否相同", df.equals(df1))
df = df1.tail(30)

# ==========================================
# 步驟 2：數據分析 (資料處理與計算買賣訊號)
# ==========================================

# 轉換欄位名稱以符合 mplfinance 的標準格式 (大小寫需相符)
# 自動偵測並轉換欄位名稱 (相容 FinMind 不同版本的欄位名)
# "date"改"Date", "open"改"Open", "max"改"High", "min"改"Low", "close"改"Close"

print("df的欄位 : ", df.columns.tolist())

rename_dict = {
    "date": "Date",
    "open": "Open",
    "max": "High",
    "min": "Low",
    "close": "Close",
}

# 判斷成交量欄位到底是叫 Trading_Volume 還是 volume
if "Trading_Volume" in df.columns:
    print("xxxxx111")
    rename_dict["Trading_Volume"] = "Volume"  # "Trading_Volume"改"Volume"
elif "volume" in df.columns:
    print("xxxxx222")
    rename_dict["volume"] = "Volume"  # "volume"改"Volume"

df = df.rename(columns=rename_dict)  # df修改欄位名稱

df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)

# 2. 計算 5日 與 20日 均線
df["MA5"] = df["Close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["MA20"] = df["Close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["MA60"] = df["Close"].rolling(window=60).mean()  # 移動平均線 (MA60) 連同過去N點平均

# 3. 判斷交叉訊號
# 建立一個訊號欄位：1 代表黃金交叉(買)，-1 代表死亡交叉(賣)
df["Signal"] = 0

# 找出 5MA 大於 20MA 的日子
# 這行會幫我們標示狀態。如果今天短均線在長均線上方就給 1，反之給 -1
df["Signal"] = np.where(df["MA5"] > df["MA20"], 1, -1)

# 透過與前一天的訊號做對比 (diff)，找出剛好「發生交叉」的那一天
# diff() 結果為 2 代表從 -1 變成 1 (黃金交叉)；-2 代表從 1 變成 -1 (死亡交叉)
# 這是找出「變盤日」的神奇函數。如果昨天是 -1（空頭），今天是 1（多頭），相減得到的差值就是 2。這代表趨勢反轉，今天就是黃金交叉買點。

df["Position_Change"] = df["Signal"].diff()

# 4. 建立繪圖專用的買賣點價格陣列 (如果沒訊號，就填上 NaN 否則會畫在 0 的位置)
# 我們故意把標記箭頭畫在 K 線的外面一點點（下方 2% 或上方 2%），這樣箭頭就不會跟 K 線重疊在一起，視覺上更清晰。
df["Buy_Price"] = np.where(
    df["Position_Change"] == 2, df["Low"] * 0.98, np.nan
)  # 畫在最低價下方 2% 處
df["Sell_Price"] = np.where(
    df["Position_Change"] == -2, df["High"] * 1.02, np.nan
)  # 畫在最高價上方 2% 處

print("--- 有觸發買賣訊號的日子 ---")
print(
    df[df["Position_Change"].isin([2, -2])][["Close", "MA5", "MA20", "Position_Change"]]
)

# ==========================================
# 步驟 3：繪製 K 線圖 (包含買賣訊號箭頭)
# ==========================================
# 1. 樣式與顏色設定
my_color = mpf.make_marketcolors(
    up="red", down="green", edge="inherit", wick="inherit", volume="inherit"
)
my_style = mpf.make_mpf_style(
    marketcolors=my_color,
    gridstyle="--",
    rc={"font.family": ["Microsoft JhengHei", "Arial Unicode MS", "sans-serif"]},
)

# 2. 【核心】建立額外的買賣點圖層 (addplot)
plots = [
    # 買點：紅色朝上箭頭 (scatter)
    mpf.make_addplot(
        df["Buy_Price"], type="scatter", markersize=100, marker="^", color="red"
    ),
    # 賣點：綠色朝下箭頭 (scatter)
    mpf.make_addplot(
        df["Sell_Price"], type="scatter", markersize=100, marker="v", color="green"
    ),
]

# 3. 繪製中文 K 線圖，並把 plots 傳進去
mpf.plot(
    df,
    type="candle",
    mav=(5, 20),
    volume=True,
    style=my_style,
    addplot=plots,  # 加入自訂的買賣箭頭圖層
    title="均線策略買賣訊號圖",
    ylabel="股價 (元)",
    ylabel_lower="成交量",
)

print("------------------------------------------------------------")  # 60個

# ==========================================
# 步驟 4：量化策略回測 (計算總報酬率)
# ==========================================

# 初始化帳戶參數
initial_capital = 1000000.0  # 初始資金 100 萬
cash = initial_capital  # 目前手頭現金
stock_shares = 0.0  # 目前持有股數
history_total_value = []  # 紀錄每天的帳戶總價值 (淨值走勢)
trade_log = []  # 紀錄交易明細

print("========== 交易明細紀錄 ==========")

# 逐日模擬交易
for date, row in df.iterrows():
    current_close = row["Close"]
    signal = row["Position_Change"]

    # 狀況一：觸發買進訊號 (黃金交叉) 且目前手上沒股票
    if signal == 2 and stock_shares == 0:
        stock_shares = cash / current_close
        cash = 0
        trade_log.append(
            f"【買進】{date.strftime('%Y-%m-%d')} | 價格: {current_close:.1f} 元 | 全額買入 {stock_shares:.1f} 股"
        )
        print(trade_log[-1])

    # 狀況二：觸發賣出訊號 (死亡交叉) 且目前手上有股票
    elif signal == -2 and stock_shares > 0:
        cash = stock_shares * current_close
        trade_log.append(
            f"【賣出】{date.strftime('%Y-%m-%d')} | 價格: {current_close:.1f} 元 | 賣出拿回現金: ${cash:,.0f} 元"
        )
        stock_shares = 0
        print(trade_log[-1])

    # 每日結算：計算當天帳戶總價值 (現金 + 股票市值)
    current_value = cash + (stock_shares * current_close)
    history_total_value.append(current_value)

print("==================================\n")

# 將資產歷史數據塞回 DataFrame 中，方便繪圖
df["Total_Value"] = history_total_value

# ==========================================
# 步驟 5：計算最終績效指標
# ==========================================
final_value = df["Total_Value"].iloc[-1]
total_return_rate = ((final_value - initial_capital) / initial_capital) * 100

# 計算同時期「買進持有的對照組報酬率」 (Buy and Hold)
buy_and_hold_return = (
    (df["Close"].iloc[-1] - df["Close"].iloc[0]) / df["Close"].iloc[0]
) * 100

print("========== 策略績效結算 ==========")
print(f"💰 初始資金： ${initial_capital:,.0f} 元")
print(f"💰 期末資產： ${final_value:,.0f} 元")
print(f"📈 策略總報酬率： {total_return_rate:.2f} %")
print(f"📊 同期純持有的報酬率 (大盤對照組)： {buy_and_hold_return:.2f} %")
print("==================================")

# ==========================================
# 步驟 6：繪製資產淨值走勢圖 (產出成果圖)
# ==========================================
# 呼叫我們先前設定好的中文字型設定，確保圖片能顯示中文

plt.figure(figsize=(10, 8))
plt.plot(df.index, df["Total_Value"], label="均線策略資產淨值", color="blue", linewidth=2)
plt.axhline(y=initial_capital, color="red", linestyle="--", label="初始資金 (100萬)")

plt.title("均線交叉策略 - 帳戶資產淨值走勢圖 (Equity Curve)")
plt.xlabel("日期")
plt.ylabel("帳戶總價值 (元)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(loc="upper left")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 讀取pickle檔案資料
df = pd.read_pickle("tmp_finmind_data1.pkl")
print(df)

day = df["date"].astype(str)  # 日期
# print(day[::5])  # syntax
openprice = df["open"].astype(float)  # 開盤價 Open
close = df["close"].astype(float)  # 收盤價 Close
high = df["max"].astype(float)  # 最高價 High
low = df["min"].astype(float)  # 最低價 Low
volume = df["Trading_Volume"].astype(float)  # 成交量（Trading_Volume）, 成交股數


plt.figure(figsize=[12, 6])

plt.plot(day, openprice, "s-", color="r", label="開盤價")
plt.plot(day, close, "o-", color="g", label="收盤價")

plt.xticks(range(0, len(day), 5), rotation=45)
plt.yticks(fontsize=10)
plt.grid(True)
plt.legend(loc="best")

plt.title("開盤價、收盤價")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 讀取pickle檔案資料
df = pd.read_pickle("tmp_finmind_data1.pkl")
# df = df.tail(5)

print("df的形狀 : ", df.shape)
print(df)

# 計算5天, 20天和60天移動平均線
df["MA5"] = df["close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["MA20"] = df["close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["MA60"] = df["close"].rolling(window=40).mean()  # 移動平均線 (MA60) 連同過去N點平均

# 繪製收盤價和移動平均線
plt.figure(figsize=(10, 8))
plt.plot(df["close"], label="收盤價", color="r")
plt.plot(df["MA5"], label="週線", color="g")
plt.plot(df["MA20"], label="月線", color="b")
plt.plot(df["MA60"], label="半年線", color="c")

plt.title("股價 5 日, 20 日和 60日移動平均線")
plt.xlabel("日期")
plt.ylabel("價格")
plt.legend(loc="best")
plt.grid(True)

show()

print("------------------------------")  # 30個

# 移動平均生成交易信號
# 買入信號: 5日均線從下方突破20日均線
# 賣出信號: 5日均線從上方跌破20日均線
df["Signal"] = 0.0
df.iloc[5:, df.columns.get_loc("Signal")] = np.where(
    df["MA5"].iloc[5:] > df["MA20"].iloc[5:], 1.0, 0.0
)
df["Signal_change"] = df["Signal"].diff()

# 找出買入和賣出的日期
buy_dates = df[df["Signal_change"] == 1].index
sell_dates = df[df["Signal_change"] == -1].index

print(f"買入日期: {buy_dates.tolist()}")
print(f"賣出日期: {sell_dates.tolist()}")

print("------------------------------")  # 30個

print("df的第0筆資料")
print("開盤價：", df["open"].iloc[0])
print("收盤價：", df["close"].iloc[0])
print("最高價：", df["max"].iloc[0])
print("最低價：", df["min"].iloc[0])
print("交易量：", df["Trading_Volume"].iloc[0])

df = df.filter(["close"])  # 取出一欄資料

print()
print(df)

df = df.rename(columns={"close": "TT"})  # df修改欄位名稱

print()
print(df)

# 報酬率公式：(Pt−Pt−1)/Pt−1

r = df["TT"].diff() / df["TT"]
print()
print(r)


print("最後一百筆資料")

r[-100:].plot()  # df直接畫出
plt.title("報酬率 最後一百筆資料")

show()

# 原本股價圖波動的很厲害，現在我們想讓它變得平滑一點，改看每 20 天的平均

P = df["TT"]  # 取出一欄資料

print(P.rolling(window=20).mean())  # 移動平均線 (MA20) 連同過去N點平均

P.plot()
P.rolling(window=20).mean().plot()  # 移動平均線 (MA20) 連同過去N點平均
P.rolling(window=40).mean().plot()  # 移動平均線 (MA60) 連同過去N點平均

plt.title("all / MA20 / MA60")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 三檔股票比較

start_date = "2019-7-30"
end_date = "2023-7-30"

# 台積電
tsm = get_stock_data("2330", start_date, end_date)
# 瑞昱
rsc = get_stock_data("2379", start_date, end_date)
# 緯創
wtc = get_stock_data("3231", start_date, end_date)

print("tsm")
print(tsm)
print("rsc")
print(rsc)
print("wtc")
print(wtc)

print("------------------------------")  # 30個

# Stock Price 股價

plt.figure(figsize=(10, 8))
tsm["open"].plot(label="tsm")
rsc["open"].plot(label="rsc")
wtc["open"].plot(label="wtc")
plt.title("Stock Price 股價", fontsize="large")
plt.legend(["台積電", "瑞昱", "緯創"], loc="upper right")

show()

plt.figure(figsize=(10, 8))
tsm["Trading_Volume"].plot(label="tsm")
rsc["Trading_Volume"].plot(label="rsc")
wtc["Trading_Volume"].plot(label="wtc")
plt.title("Volume 成交股數", fontsize="large")
plt.legend(["台積電", "瑞昱", "緯創"], loc="upper right")

show()

print("------------------------------")  # 30個

# market capitalisation 市值

tsm["marktCap"] = tsm["open"] * tsm["Trading_Volume"]
rsc["marktCap"] = rsc["open"] * rsc["Trading_Volume"]
wtc["marktCap"] = wtc["open"] * wtc["Trading_Volume"]

tsm["marktCap"].plot(label="TSM", figsize=(15, 7))
rsc["marktCap"].plot(label="rsc")
wtc["marktCap"].plot(label="wtc")

plt.title("Market Capitalisation 市值", fontsize="large")
plt.legend(["台積電", "瑞昱", "緯創"], loc="upper right")

show()

print("------------------------------")  # 30個

# Moving Averages for Stock Price Analysis With Python
# As we know the stock prices are highly volatile and prices change quickly.To observe any trend or pattern e can take the help of a 50-day 200-day average.

tsm["MA50"] = tsm["open"].rolling(50).mean()
tsm["MA200"] = tsm["open"].rolling(200).mean()
print(type(tsm["MA50"]))
ax = plt.subplot(311)
ax.plot(tsm["open"])
ax.plot(tsm["MA50"])
ax.plot(tsm["MA200"])
ax.set_title("台積電平均移動線:MA50 VS MA200", fontsize="large")
ax.legend(["MA200", "MA50"])

ax = plt.subplot(312)
rsc["MA50"] = rsc["open"].rolling(50).mean()
rsc["MA200"] = rsc["open"].rolling(200).mean()
ax.plot(rsc["open"])
ax.plot(rsc["MA50"])
ax.plot(rsc["MA200"])
ax.legend(["MA200", "MA50"])
ax.set_title("瑞昱平均移動線:MA50 VS MA200", fontsize="large")

ax = plt.subplot(313)
wtc["MA50"] = wtc["open"].rolling(50).mean()
wtc["MA200"] = wtc["open"].rolling(200).mean()
ax.plot(wtc["open"])
ax.plot(wtc["MA50"])
ax.plot(wtc["MA200"])
ax.legend(["MA200", "MA50"])
ax.set_title("緯創平均移動線:MA50 VS MA200", fontsize="large")

plt.tight_layout()

show()

print("------------------------------")  # 30個

# Scattered Plot Matrix散點圖矩陣
from pandas.plotting import scatter_matrix

data = pd.concat([tsm["open"], rsc["open"], wtc["open"]], axis=1)
data.columns = ["台積電Open", "瑞昱Open", "緯創Open"]
scatter_matrix(data, figsize=(8, 8), hist_kwds={"bins": 250})

show()

print("------------------------------")  # 30個

# Percentage Increase in Stock Value 股票價值增加百分比

#  A percentage increase in stock value is the change in stock comparing that to the previous day. The bigger the value either positive or negative the volatile the stock is.
# 股票價值增長百分比 股票價值增加的百分比是股票與前一天相比的變化。正值或負值越大，股票的波動性越大。

# Volatility
tsm["returns"] = (tsm["close"] / tsm["close"].shift(1)) - 1
rsc["returns"] = (rsc["close"] / rsc["close"].shift(1)) - 1
wtc["returns"] = (wtc["close"] / wtc["close"].shift(1)) - 1
tsm["returns"].hist(bins=100, label="Tsm", alpha=0.5, figsize=(15, 7))
rsc["returns"].hist(bins=100, label="Rsc", alpha=0.5)
wtc["returns"].hist(bins=100, label="Wtc", alpha=0.5)
plt.title("Percentage Increase in Stock Value 股票價值增加百分比", fontsize="large")
plt.legend(["台積電", "瑞昱", "緯創"], loc="upper right")

show()

print("------------------------------------------------------------")  # 60個
print("使用 FinMind SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 分時圖 不知道是什麼意義
# mplfinance 的使用

"""
python 用 mplfinance 中的 candlestick_ohlc 畫分時圖

matplotlib.finance獨立出來成爲mplfinance，
而mplfinance中的candlestick_ochl和candlestick_ohlc一般用來畫股票的K線圖。

我需要分析分時圖，也就是一分鐘的行情，
這個時候就不能直接用candlestick_ochl函數，因爲candlestick_ochl中x軸最小的單位是日期，不是分鐘。

經過對mplfinance的源代碼進行分析，問題在於matplotlib的date2num將日期轉換爲浮點數，
浮點數的整數部分表示日期，小數部分代表小時和分鐘。比如下面4個時間段是連續的分鐘。

時間 	date2num之後 	乘以1440
2018/09/17-21:34 	736954.8986 	1061215054
2018/09/17-21:35 	736954.8993 	1061215055
2018/09/17-21:36 	736954.9000 	1061215056
2018/09/17-21:37 	736954.9007 	1061215057

可以看出date2num函數計算之後，4個時間的整數部分都是736954，
導致在X軸上這4個時間段都重疊在一起，無法區分了。
要達到的效果是每一個分鐘也能成爲一個整數，這樣就可以顯示出來了。
那麼一天是24小時，每小時60分鐘，那麼一天就是1440分鐘，
將date2num計算的浮點數乘以1440就可以將每一分鐘轉爲整數，那麼就可以在x軸上。

最後還需要對x軸格式化，因爲自己對x軸進行了處理（乘以1440），
採用默認的格式化是亂碼。需要自定義x軸的格式化函數。

pip install mplfinance
pip install --upgrade mplfinance
"""

import matplotlib.dates as dates
from matplotlib.ticker import Formatter
from mplfinance.original_flavor import candlestick_ohlc

df = pd.DataFrame(
    [
        #    時間            開盤, 最高 ,最低, 收盤
        ["2018/09/17-21:34", 3646, 3650, 3644, 3650],
        ["2018/09/17-21:35", 3650, 3650, 3648, 3648],
        ["2018/09/17-21:36", 3650, 3650, 3648, 3650],
        ["2018/09/17-21:37", 3652, 3654, 3648, 3652],
    ]
)

# df.plot()
# show()

print(df)

df.columns = ["時間", "開盤", "最高", "最低", "收盤"]

print("原時間")
print(df["時間"])

# 修改時間格式
df["時間"] = pd.to_datetime(df["時間"], format="%Y/%m/%d-%H:%M")

print()
print(df)

# matplotlib的date2num將日期轉換爲浮點數，整數部分區分日期，小數區分小時和分鐘
# 因爲小數太小了，需要將小時和分鐘變成整數，需要乘以24（小時）×60（分鐘）= 1440，這樣小時和分鐘也能成爲整數
# 這樣就可以一分鐘就佔一個位置

print("原時間")
print(df["時間"])

# 時間改成 1970/1/1至今的"分數"
df["時間"] = df["時間"].apply(lambda x: dates.date2num(x) * 1440)

print("新時間")
print(df["時間"])

data_mat = df.values
print("df.values")
print(df.values)

fig, ax = plt.subplots(figsize=(8, 5))

fig.subplots_adjust(bottom=0.1)
candlestick_ohlc(
    # ax, data_mat, colordown="#53c156", colorup="#ff1717", width=0.2, alpha=1
    ax,
    data_mat,
    colordown="green",
    colorup="red",
    width=0.2,
    alpha=1,
)


# 將x軸的浮點數格式化成日期小時分鐘
# 默認的x軸格式化是日期被dates.date2num之後的浮點數，因爲在上面乘以了1440，所以默認是錯誤的
# 只能自己將浮點數格式化爲日期時間分鐘
# 參考https://matplotlib.org/examples/pylab_examples/date_index_formatter.html
class MyFormatter(Formatter):
    def __init__(self, dates, fmt="%Y%m%d %H:%M"):
        self.dates = dates
        self.fmt = fmt

    def __call__(self, x, pos=0):
        "Return the label for time x at position pos"
        ind = int(np.round(x))
        # ind就是x軸的刻度數值，不是日期的下標

        return dates.num2date(ind / 1440).strftime(self.fmt)


print()
print(data_mat[:, 0])
print()

formatter = MyFormatter(data_mat[:, 0])
ax.xaxis.set_major_formatter(formatter)

for label in ax.get_xticklabels():
    label.set_rotation(20)
    label.set_horizontalalignment("right")
plt.title("畫分時圖")

show()

print("------------------------------------------------------------")  # 60個
print("使用 twstock ST")
"""
pip install twstock
pip install twstock --upgrade  # 更新套件

twstock 台灣股市股票價格擷取
https://pypi.org/project/twstock/
"""
print("------------------------------------------------------------")  # 60個

stock_id = "2330"  # 2330台積電
stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

# 建立物件後，即取得最近31個收盤價
print("股票代號   : ", stock.sid)
print("資料長度 :", len(stock.price))

print("個股資訊\n", twstock.codes[stock_id])

print("各日資料(近31日)")
print("各日收盤價:", stock.price)  # 最近31個收盤價
print("各日最高價:", stock.high)
print("各日最低價:", stock.low)
print("各日成交股數:", stock.capacity)
print("各日的日期:", stock.date)

print("最近6個收盤價：")
print(stock.price[-6:])  # 近6日之收盤價

print("------------------------------")  # 30個

print("最新資料")
print("日期：", stock.date[-1])
print("開盤價：", stock.open[-1])
print("最高價：", stock.high[-1])
print("最低價：", stock.low[-1])
print("收盤價：", stock.price[-1])

print("------------------------------")  # 30個

plt.title("台積電 最近31個收盤價")
plt.plot(stock.price)
show()

print("------------------------------")  # 30個

stocklist = stock.fetch_from(2026, 1)  # 取得 2026年1月 至今 所有資料
print("資料長度 :", len(stocklist))
print(type(stocklist))

print("資料長度 :", len(stock.price))

plt.title("台積電")
plt.xlabel("2026年1月以來的交易天數")
plt.ylabel("價格")
plt.plot(stock.price)
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# fetch() 取得當月資料

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

# 使用語法：（查詢某年某月的股票資料）
# stock.fetch(year, month)  # 取得 年月 當月 資料

stocklist = stock.fetch(2026, 12)  # 取得 2026年12月 當月 資料
print(len(stocklist))

print("前5筆資料")
cnt = 0
for s in stocklist:
    print("全  部 :", s)
    print("日  期 :", s.date.strftime("%Y-%m-%d"))
    print("開盤價 :", s.open)
    print("最高價 :", s.high)
    print("最低價 :", s.low)
    print("收盤價 :", s.close)
    print("---------------")  # 15個
    cnt += 1
    if cnt > 4:
        break

print("------------------------------------------------------------")  # 60個

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

stocklist = stock.fetch(2026, 12)  # 取得 2026年12月 當月 資料
print(type(stocklist))
print("len :", len(stocklist))

listx = []
listy = []
for s in stocklist:
    listx.append(s.date.strftime("%Y-%m-%d"))
    listy.append(s.close)

plt.figure(figsize=[10, 8])

plt.title("2026年12月股價")
plt.xlabel("日期")
plt.ylabel("股價")
plt.plot(listx, listy, "r:s")

plt.xticks(rotation=45)
plt.grid("k:", alpha=0.5)

show()

print("------------------------------")  # 30個

stock_ids = [stock_id1, stock_id2, stock_id3]
plt.figure(figsize=[10, 8])
for stock_id in stock_ids:
    stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件
    stocklist = stock.fetch(2019, 12)  # 取得 2019年12月 當月 資料
    listx = []
    listy = []
    for s in stocklist:
        listx.append(s.date.strftime("%Y-%m-%d"))
        listy.append(s.close)

    plt.plot(listx, listy)
    plt.xticks(rotation=45)

show()

print("------------------------------------------------------------")  # 60個

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

# 取得最近31筆資料

# 建立 x, y 軸串列，x 軸為日期時間(date)，y 軸為收盤價(close)
# 印出 stock.data[0]，可以觀察到「close」就是收盤價的價位資料

print(len(stock.data))
print(stock.data)  # 取得最近31筆資料
print()
print(stock.data[0])  # 第0筆資料

stocklist1 = stock.fetch(2023, 1)  # 取得 2023年1月 當月 資料
stocklist2 = stock.fetch(2023, 2)  # 取得 2023年2月 當月 資料

stocklist = stocklist1 + stocklist2

listx = []
listy = []
for value in stocklist:
    listx.append(value.date.strftime("%Y-%m-%d"))
    listy.append(value.close)

plt.figure(num="股票分析", figsize=(10, 10))

plt.xlabel("日期")
plt.ylabel("股價")
plt.title("股票分析")

plt.plot(listx, listy, color="red", markersize="16", marker=".")

plt.xticks(rotation=45)

show()

print("------------------------------------------------------------")  # 60個

stock_id = "2317"  # 2317鴻海

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

slist = []

plt.figure(figsize=[12, 30])
for i in range(1, 13):
    print("2019 年", i, "月")
    stocklist = stock.fetch(2019, i)  # 取得 2019年i月 的資料
    [slist.append(s) for s in stocklist]
    listx = [s.date.strftime("%d") for s in stocklist]
    listy = [s.close for s in stocklist]
    print("共有 :", len(slist), "筆資料")

    plt.subplot(4, 3, i)
    plt.xticks(rotation=45)
    plt.title(label="{}月".format(i))
    plt.plot(listx, listy)
    time.sleep(5)
    if i == 6:
        time.sleep(20)
show()

print("取得資料數")
print(slist)

print("------------------------------")  # 30個

# 將資料寫出到csv檔
# 比較看看
filename = (
    "D:/_git/vcs/_1.data/______test_files1/__RW/_csv/stock_data_2019_2330bbbbccc.csv"
)

with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(slist)

plt.figure(figsize=(20, 5))
plt.plot([x.close for x in slist])
plt.title("2019年資料")
plt.title()
show()

print("------------------------------")  # 30個

print("讀取csv檔, 並畫出")

filename = "D:/_git/vcs/_1.data/______test_files1/__RW/_csv/stock_data_2019_2330.csv"

with open(filename, "r", newline="") as f:
    datas = csv.reader(f)
    listx = []
    listy = []
    # debug
    # for data in datas:
    #    print(data)
    for data in datas:
        listx.append(data[0])
        listy.append(data[5])

    # print(len(datas))
    print(len(listx), len(listy))
    plt.figure(figsize=(16, 6))
    plt.plot(listx, listy)
    plt.yticks(range(10, 200, 10))
    plt.title("2019年資料")
    show()
    print([x[6] for x in datas])
    print(type(datas))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# twstock 各個 API 比較

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

# 最近31筆資料
data = stock.fetch_31()
print("資料長度 :", len(data))

# 某年月 當月 資料
data = stock.fetch(2026, 10)  # 取得 2026年10月 當月 資料
print("資料長度 :", len(data))

# 某年月 至今 所有資料
data = stock.fetch_from(2026, 10)  # 取得 2026年10月 至今 所有資料
print("資料長度 :", len(data))

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date")

df[["close", "open", "high", "low"]].plot()  # df直接畫出
show()

# 計算5天, 20天和60天移動平均線
df["MA5"] = df["close"].rolling(window=5).mean()  # 移動平均線 (MA5) 連同過去N點平均
df["MA20"] = df["close"].rolling(window=20).mean()  # 移動平均線 (MA20) 連同過去N點平均
df["MA60"] = df["close"].rolling(window=60).mean()  # 移動平均線 (MA60) 連同過去N點平均

df[["MA5", "MA20", "MA60"]].plot(figsize=(10, 5))  # df直接畫出 + 圖片大小
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

ma_p = stock.moving_average(stock.price, 5)
print("五日均價:", ma_p)
ma_c = stock.moving_average(stock.capacity, 5)
print("五日均量:", ma_c)
ma_p_cont = stock.continuous(ma_p)
print("五日均價持續天數:", ma_p_cont)
ma_br = stock.ma_bias_ratio(5, 10)
print("五日、十日乖離率:", ma_br)
ma_brp = stock.ma_bias_ratio_pivot(stock.price, 5, True)
print("正乖離率轉折位置:", ma_brp)
ma_brp2 = stock.ma_bias_ratio_pivot(stock.price, 5, False)
print("負乖離率轉折位置:", ma_brp2)

print("------------------------------")  # 30個

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

print(stock.moving_average(stock.price, 5))
print(stock.moving_average(stock.capacity, 5))

realdata = twstock.realtime.get(stock_id)  # 即時資料

data = stock.moving_average(stock.price, 5)

plt.plot(list(range(len(data))), data)

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("判斷 四大買點、四大賣點")

from twstock import BestFourPoint

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

bfp = BestFourPoint(stock)

bfp_buy = bfp.best_four_point_to_buy()
print("是否為四大買點:", bfp_buy)
bfp_sell = bfp.best_four_point_to_sell()
print("是否為四大賣點:", bfp_sell)
bfp_result = bfp.best_four_point()
print("綜合判斷:", bfp_result)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "tmp_stockyear2017.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# 轉換 123/04/05 => 2034-04-05
def convert_tw_date_to_ad(tw_date):
    # 分割日期為年、月、日
    year, month, day = map(int, tw_date.split("/"))
    # 將民國年轉換為西元年
    year += 1911
    # 重組日期並返回
    return f"{year}-{month:02d}-{day:02d}"


filename = "data/ST43_3479_202310.csv"  # 安勤3479 2023年10月資料

with open(filename) as csvfile:  # 開啟csv檔案
    csv_reader = csv.reader(csvfile)
    for _ in range(5):  # 跳過前 5 列
        next(csv_reader)
    list_data = list(csv_reader)
    data_without_last_row = list_data[:-1]  # 跳過最後一列

    mydates, highPrices, lowPrices, closePrices = [], [], [], []

    for line in data_without_last_row:
        try:
            # 將日期轉換為西元年格式
            # 第0欄 日期
            converted_date = convert_tw_date_to_ad(line[0])
            print(line[0], converted_date)
            # 使用 strptime 解析轉換後的日期字串
            parseDate = datetime.datetime.strptime(converted_date, "%Y-%m-%d")
            currentDate = parseDate.strftime("%Y-%m-%d")  # 轉換後日期
            # 第4欄 最高
            highPrice = eval(line[4])  # 設定最高價
            # 第5欄 最低
            lowPrice = eval(line[5])  # 設定最低價
            # 第6欄 收盤
            closePrice = eval(line[6])  # 設定收盤價
        except Exception:
            print(f"有缺值 {line}")
        else:
            highPrices.append(highPrice)  # 儲存最高價
            lowPrices.append(lowPrice)  # 儲存最低價
            closePrices.append(closePrice)  # 儲存收盤價
            mydates.append(currentDate)  # 儲存日期

fig = plt.figure(figsize=(12, 8))
plt.plot(mydates, highPrices, "-*", label="最高價")
plt.plot(mydates, lowPrices, "-o", label="最低價")
plt.plot(mydates, closePrices, "-^", label="收盤價")
fig.autofmt_xdate()  # 日期旋轉
plt.ylabel("價格")
plt.legend(loc="best")
plt.title("2023年10月安勤公司日線圖")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("讀取資料存入資料庫")

import sqlite3

stock_id = "2330"  # 2330台積電

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

data = stock.fetch_from(2026, 10)  # 取得 2026年10月 的資料

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])
df.set_index("date", inplace=True)
print("檢視前幾行\n", df.head())

conn = sqlite3.connect("tmp_" + stock_id + ".db")
df.to_sql(stock_id, conn, if_exists="replace")
print("已經將股票資料存入SQLite資料庫...")


print("------------------------------------------------------------")  # 60個

stock = twstock.realtime.get("2330")
buyPrice = stock["realtime"]["best_bid_price"]
buyNum = stock["realtime"]["best_bid_volume"]

selPrice = stock["realtime"]["best_ask_price"]
selNum = stock["realtime"]["best_ask_volume"]

dict2330 = {"BVolumn": buyNum, "Buy": buyPrice, "Sell": selPrice, "SVolumn": selNum}

df2330 = pd.DataFrame(dict2330, index=range(1, 6))
print("台積電最佳五檔價量表")
print(df2330)

print("------------------------------------------------------------")  # 60個

# 股票即時交易資訊

print("即時資料, 1檔 / 3檔")

realdata = twstock.realtime.get(stock_id)  # 即時資料
# realdata = twstock.realtime.get([stock_id1, stock_id2, stock_id3])  # 即時資料
print(realdata)

print("是否讀取成功：", realdata["success"])

if realdata["success"]:  # 如果讀取成功
    print("timestamp", realdata["timestamp"])
    print("股票名稱：", realdata["info"]["name"])
    print("股票代碼：", realdata["info"]["code"])
    print("地區：", realdata["info"]["channel"])
    print("股票名稱：", realdata["info"]["name"])
    print("公司全名：", realdata["info"]["fullname"])
    print("現在時間：", realdata["info"]["time"])
    print("開盤價：", realdata["realtime"]["open"])
    print("最高價：", realdata["realtime"]["high"])
    print("最低價：", realdata["realtime"]["low"])
    print("最新成交價：", realdata["realtime"]["latest_trade_price"])
    print("成交量：", realdata["realtime"]["trade_volume"])
    print("累計成交量：", realdata["realtime"]["accumulate_trade_volume"])
    print("最佳5檔賣出價：", realdata["realtime"]["best_bid_price"])
    print("最佳5檔賣出量：", realdata["realtime"]["best_bid_volume"])
    print("最佳5檔買進價：", realdata["realtime"]["best_ask_price"])
    print("最佳5檔買進量：", realdata["realtime"]["best_ask_volume"])
else:
    print("錯誤：" + realdata["rtmessage"])

stock_id = "2330"  # 2330台積電

realdata = twstock.realtime.get(stock_id)  # 即時資料

print("realdata")
print(realdata)

result = pd.DataFrame(realdata).T.iloc[1:3]
result.columns = [
    "股票代碼",
    "地區",
    "股票名稱",
    "公司全名",
    "現在時間",
    "最新成交價",
    "成交量",
    "累計成交量",
    "最佳5檔賣出價",
    "最佳5檔賣出量",
    "最佳5檔買進價",
    "最佳5檔買進量",
    "開盤價",
    "最高價",
    "最低價",
]
print("result")
print(result.T)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

stock_id = "2317"  # 2317鴻海

stock = twstock.Stock(stock_id)  # 以股票代號建立 Stock 物件

realdata = twstock.realtime.get(stock_id)  # 即時資料
print(realdata)

if realdata["success"]:
    print("即時股票資料：")
    print(realdata)  # 即時資料
    print("目前股價：")
    print(realdata["realtime"]["latest_trade_price"])  # 即時價格 最新成交價
    realprice = realdata["realtime"]["latest_trade_price"]  # 目前股價
    if realprice == "-":
        print("找不到資料")
    else:
        print("目前股價：" + realprice)
else:
    print("錯誤：" + realdata["rtmessage"])


print("監控即時股價")

stock_id = "2317"  # 2317鴻海

while True:
    realdata = twstock.realtime.get(stock_id)  # 即時資料
    if realdata["success"]:
        realprice = realdata["realtime"]["latest_trade_price"]  # 目前股價
        print("目前股價：" + str(realprice))
    else:
        print("錯誤：" + realdata["rtmessage"])

    for i in range(300):  # 每5分鐘讀一次
        time.sleep(1)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 twstock SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 twse ST")
print("------------------------------------------------------------")  # 60個

print("讀取上市公司基本資料")

# r = requests.get("https://dts.twse.com.tw/opendata/t187ap03_L.csv")  # 網址上是個 csv 檔, 同下
# r.encoding = "big5"
filename = "data/t187ap03_L.csv"

# df = pd.read_csv(filename, index_col=False, skiprows=1)
df = pd.read_csv(filename, index_col=False)

# df.drop(df.index[len(df.index) - 1], inplace=True)

print("df的形狀")
print(df.shape)

print("全部df")
print(df)
print("---------------")  # 15個
print("df的公司代號")
print(df["公司代號"])
print("---------------")  # 15個
print("df的公司代號==2330")
print(df[df["公司代號"] == 2330])

print("------------------------------")  # 30個

print("讀取上櫃公司基本資料")

# r = requests.get("https://dts.twse.com.tw/opendata/t187ap03_O.csv")  # 網址上是個 csv 檔, 同下
# r.encoding = "big5"
filename = "data/t187ap03_O.csv"

# df = pd.read_csv(StringIO(r.text), index_col=False, skiprows=1)
df = pd.read_csv(filename, index_col=False)

# df.drop(df.index[len(df.index)-1], inplace=True)

print(df)

print("------------------------------")  # 30個

print("讀取興櫃公司基本資料")

# r = requests.get("https://dts.twse.com.tw/opendata/t187ap03_R.csv")  # 網址上是個 csv 檔, 同下
# r.encoding = "big5"

# df = pd.read_csv(StringIO(r.text), index_col=False, skiprows=1)

filename = "data/t187ap03_R.csv"

df = pd.read_csv(filename, index_col=False, skiprows=1)

df.drop(df.index[len(df.index) - 1], inplace=True)
print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("下載月營收")


def monthly_report(year, month):
    # 假如是西元，轉成民國
    if year > 1911:
        year -= 1911

    url = (
        "https://mops.twse.com.tw/nas/t21/sii/t21sc03_"
        + str(year)
        + "_"
        + str(month)
        + "_0.html"
    )
    if year <= 98:
        url = (
            "https://mops.twse.com.tw/nas/t21/sii/t21sc03_"
            + str(year)
            + "_"
            + str(month)
            + ".html"
        )

    # 偽瀏覽器
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36"
    }

    print(url)

    # 下載該年月的網站，並用pandas轉換成 dataframe
    r = requests.get(url, headers)
    r.encoding = "big5"
    html_df = pd.read_html(StringIO(r.text))

    print(html_df)

    # 處理一下資料
    if html_df[0].shape[0] > 500:
        df = html_df[0].copy()
    else:
        df = pd.concat([df for df in html_df if df.shape[1] <= 11])

    print(df)

    # df = df[list(range(0,10))]
    # column_index = df.index[(df[0] == "公司代號")][0]
    # df.columns = df.iloc[column_index]
    # df["當月營收"] = pd.to_numeric(df["當月營收"], "coerce")
    # df = df[~df["當月營收"].isnull()]
    # df = df[df["公司代號"] != "合計"]

    return df


df = monthly_report(2017, 1)

print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("下載財報")


def financial_statement(year, season, exchange="sii", type="綜合損益表"):
    if year > 1911:
        year -= 1911

    if type == "綜合損益表":
        url = "http://mops.twse.com.tw/mops/web/ajax_t163sb04"
    elif type == "資產負債表":
        url = "http://mops.twse.com.tw/mops/web/ajax_t163sb05"
    elif type == "營益分析查詢彙總表":
        url = "http://mops.twse.com.tw/mops/web/ajax_t163sb06"
    else:
        print("type does not match")

    print(url)

    # 一些參數：
    # TYPEK => 市場別
    # sii>上市
    # otc>上櫃
    # rotc>興櫃
    # pub>公開發行

    # year => 年度
    # season => 季別
    r = requests.post(
        url,
        {
            "encodeURIComponent": 1,
            "step": 1,
            "firstin": 1,
            "off": 1,
            "TYPEK": exchange,
            "year": year,
            "season": season,
        },
    )

    r.encoding = "utf8"
    dfs = pd.read_html(r.text)

    print(dfs)

    for i, df in enumerate(dfs):
        df.columns = df.iloc[0]
        dfs[i] = df.iloc[1:]

    df = pd.concat(dfs).applymap(lambda x: x if x != "--" else np.nan)
    df = df[df["公司代號"] != "公司代號"]
    df = df[~df["公司代號"].isnull()]
    if any(df.columns.str.contains("合計：")):
        df = df.loc[:, ~df.columns.str.contains("合計：")]
    return df


""" NG
df = financial_statement(2017, 2, type="營益分析查詢彙總表")
print(df[df["公司名稱"]=="台泥"])
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("國內主要金融指標")

# 政府開放資料平台 - 國內主要金融指標
# https://data.gov.tw/dataset/30815

url_by_month = "https://apiservice.mol.gov.tw/OdService/download/A17030000J-000037-51i"
print(url_by_month)

r = requests.get(url_by_month)
df = pd.read_csv(StringIO(r.text))

print(df.set_index("月別"))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" NG 資料抓不下來
print("讀取 Nasdaq 的股價歷史資料")

symbol = "GOOG".lower()

url_template = "https://www.nasdaq.com/symbol/{symbol}/historical"
url = url_template.format(symbol=symbol)
print(url)

rs = requests.session()
r = rs.get(url)
soup = BeautifulSoup(r.text, "lxml")
params = soup.select("#getFile input")
# 時間長短：5d, 1m, 3m, 6m, 1y, 18m, 2y, 3y, 4y, 5y, 6y, 7y, 8y, 9y, 10y
timeframe = "{timestr}|true|{symbol}".format(timestr="3m", symbol=symbol.upper())
payload = {}

for tag in params:
    if tag["name"] != "ctl00$quotes_content_left$submitString":
        payload[tag["name"]] = tag["value"]
    else:
        payload[tag["name"]] = timeframe

#r = rs.post(url, data=payload)
r = rs.post(url, data=payload, verify=False)
print(r.text)
"""

print("------------------------------------------------------------")  # 60個

""" NG 資料抓不下來
print("讀取 NASDAQ, NYSE, AMEX 公司資料")

url_template = "https://www.nasdaq.com/screening/companies-by-industry.aspx?exchange={}&render=download"

url = url_template.format("NASDAQ")

df = pd.read_csv(url)
df = df.loc[:, ~df.columns.str.contains("Unnamed")]
print(df)
"""

print("------------------------------------------------------------")  # 60個

print("讀取景氣對策信號")

"""
網址：政府開放資料 - 國發會 景氣指標及燈號
https://www.ndc.gov.tw/News_Content.aspx?n=9D32B61B1E56E558&sms=9D3CAFD318C60877&s=C367F13BF38C5711
應用：
可以利用景氣對策信號判斷 ETF 的進入點。
"""

""" NG 無檔案
from io import BytesIO

# 讀取 .xlsx 檔

r = requests.get("https://ws.ndc.gov.tw/Download.ashx?u=LzAwMS9hZG1pbmlzdHJhdG9yLzEwL3JlbGZpbGUvNTc4MS82MzkyL2VmMWQ4ZjliLTMxOGMtNDFmZC1hNzgzLWVjNGY5MTMwMjRmOC54bHN4&n=5paw6IGe56i%2f6ZmE5Lu25pW45YiXLnhsc3g%3d&icon=..xlsx")
df = pd.read_excel(BytesIO(r.content))

df = df.set_index("DATE")

df["2010-01-01":]["景氣對策信號綜合分數"].plot()

show()
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 直接取得csv檔資料

datestr = "20240716"

url = (
    "https://www.twse.com.tw/exchangeReport/MI_INDEX?response=csv&date="
    + datestr
    + "&type=ALLBUT0999"
)
print(url)

# 下載股價
response = requests.get(url)
# print(response.text)  # HTML網頁內容, 即csv檔的內容

r_text = response.text.split("\n")

r_text = [i for i in r_text if len(i.split('",')) == 17 and i[0] != "="]

data = "\n".join(r_text)

df = pd.read_csv(StringIO(data), header=0)

df = df.drop(columns=["Unnamed: 16"])

stock_symbol = "2330"  # 台積電
filter_df = df[df["證券代號"] == stock_symbol]
print(filter_df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("下載台股單日股價行情")

datestr = "20180131"

r = requests.get(
    "http://www.twse.com.tw/exchangeReport/MI_INDEX?response=csv&date="
    + datestr
    + "&type=ALL"
)

# pandas 會自動把字串裡的單一引號 (") 去除

df = pd.read_csv(
    StringIO(
        "\n".join(
            [
                i.translate({" ": None})
                for i in r.text.split("\n")
                if len(i.split('",')) == 17 and i[0] != "="
            ]
        )
    ),
    header=0,
    thousands=",",
)

df = df.loc[:, ~df.columns.str.contains("Unnamed")]

print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("台股股價歷史資料")

print("讀取台股股價資料")

url = "http://www.twse.com.tw/exchangeReport/STOCK_DAY"
params = {}
params["stockNo"] = "2330"
params["date"] = "20160101"
params["response"] = "csv"

r = requests.get(url, params=params)

df = pd.read_csv(
    StringIO(r.text), engine="python", skiprows=1, skipfooter=4, thousands=","
)


def DateConvert(twdate):
    x = twdate.split("/")
    return datetime.date(int(x[0]) + 1911, int(x[1]), int(x[2]))


df["日期"] = df["日期"].map(DateConvert)
df = df.loc[:, ~df.columns.str.contains("Unnamed")]
print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 台灣證券交易所，個股日成交資訊
search_date = "20220101"
search_stock = "2330"
url = (
    "https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date="
    + search_date
    + "&stockNo="
    + search_stock
)

# 取得股票資料json字串
html_data = requests.get(url)
# print(html_data.text)

# 從json字串轉為python的字典格式
json_data = json.loads(html_data.text)
datas = json_data["data"]
fields = json_data["fields"]
print(datas)  # 由List組成的二維陣列
print(fields)

# 存成Pandas的Dataframe
df = pd.DataFrame(datas, columns=fields)
print(df)

# Pandas匯出
# 轉成csv檔
df.to_csv("./month_stock.csv", encoding="big5")
# 轉成xlsx檔
df.to_excel("./month_stock.xlsx", encoding="big5")
# 轉成html檔
df.to_html("./month_stock.html")

# 抓一整年的資料 2022年
year_df = pd.DataFrame()
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Safari/537.36"
}
search_year = "2022"
search_stock = "2330"
# url = "https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date="+search_date+"&stockNo="+search_stock

# 從1到12月
for m in range(1, 13):
    print(m)
    url = (
        "https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date="
        + search_year
        + "{0:02d}01&stockNo="
        + search_stock
    ).format(m)
    print(url)

    # 取得股票資料json字串
    html_data = requests.get(url, headers=headers)
    # print(html_data.text)

    # 從json字串轉為python的字典格式
    json_data = json.loads(html_data.text)
    datas = json_data["data"]
    fields = json_data["fields"]

    # 存成Pandas的Dataframe
    month_df = pd.DataFrame(datas, columns=fields)
    # print(month_df)

    # 合併於整年的Dataframe
    year_df = year_df.append(month_df, ignore_index=True)

# print(year_df)
# 轉成csv檔
year_df.to_csv("./year_stock.csv", encoding="big5")

print("------------------------------------------------------------")  # 60個

# 讀取csv
df = pd.read_csv("./month_stock.csv", encoding="big5")
# print(df)

"""
# 讀取excel
df2 = pd.read_excel("./month_stock.xlsx")
print(df2)

# 讀取html
df3 = pd.read_html("./month_stock.html", encoding="utf8")
print(df3)
"""

# 使用 Matplotlib 畫圖

# 篩選我們要的資料
date = df["日期"]
high_price = df["最高價"]
low_price = df["最低價"]
end_price = df["收盤價"]

# 繪圖
# plt.plot(date, high_price)
# plt.plot(date, low_price)
# plt.plot(date, end_price)

plt.plot(date, high_price, color="#ff2121")
plt.plot(date, low_price, color="#00bd42", linewidth=5)
plt.plot(date, end_price, color="#005de0", linestyle="dashed")

"""
plt.xlabel("日期")
plt.ylabel("價格")
plt.legend(["最高價", "最低價", "收盤價"], loc="lower right")    # 圖示，共有左下、左上、右下、右上四個方位
plt.title("110年8月股市趨勢圖")
"""
plt.grid(True)

# 存成圖片, 要放在show()之前
# plt.savefig("matplotlib_chart.png")

show()

# 使用 Pandas 畫圖

# 篩選我們要的資料
chart_df = df[["日期", "最高價", "最低價", "收盤價"]]
# 將日期設為x軸
chart_df.set_index("日期", inplace=True)
print(chart_df)

# 繪圖
chart = chart_df.plot(xlabel="日期", ylabel="價格", title="110年8月股市趨勢圖", legend=True)
# chart = chart_df.plot(xlabel="日期", ylabel="價格", title="109年股市趨勢圖", legend=True)
plt.grid()


# 存成圖片, 要放在show()之前
# plt.savefig("pandas_chart.png")
# 顯示圖片

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 4.5 台灣證券交易所API
# 這個API長得大概像這樣:
# http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20160501&stockNo=2330
# 比較重要的地方是date這個參數, 基本上你給的值一定要是yyyyMMdd的形式, 但是真正作用的只有yyyy與MM, 因為他會把這段request解讀成你想要看stockNo股票在yyyy年MM月的紀錄, 所以dd基本上沒有太大意義, 但卻是不可少的部分.

TWSE_URL = "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json"


def get_web_content(search_stock, current_date):
    resp = requests.get(TWSE_URL + "&date=" + current_date + "&stockNo=" + search_stock)
    if resp.status_code != 200:
        return None
    else:
        return resp.json()  # 把JSON字串解析成Python物件 ~~ data = json.loads(resp.text)


def get_data(search_stock, current_date):
    info = list()
    resp = get_web_content(search_stock, current_date)
    if resp is None:
        return None
    else:
        if resp["data"]:
            for data in resp["data"]:
                record = {
                    "日期": data[0],
                    "開盤價": data[3],
                    "收盤價": data[6],
                    "成交筆數": data[8],
                }
                info.append(record)
        return info


def get_stock_data_twse(search_stock):
    current_date = time.strftime("%Y%m%d")
    current_year = time.strftime("%Y")
    current_month = time.strftime("%m")
    print("Processing data for %s %s..." % (current_year, current_month))
    get_data(search_stock, current_date)
    collected_info = get_data(search_stock, current_date)
    for info in collected_info:
        print(info)


search_stock = "2330"
get_stock_data_twse(search_stock)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 臺灣證券交易所-基本市況報導網站 MIS
# https://mis.twse.com.tw/stock/

# 元大寶來台灣卓越50證券投資信託基金
# TPE: 0050

url = "https://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch=tse_0050.tw"
response = requests.get(url)
json_data = json.loads(response.text)

print(type(json_data))
print(json_data)

print("全名 :", json_data["msgArray"][0]["nf"])
print("簡稱 :", json_data["msgArray"][0]["n"])
print("最高 :", json_data["msgArray"][0]["h"])
print("最低 :", json_data["msgArray"][0]["l"])
print("昨收 :", json_data["msgArray"][0]["y"])
print("開盤 :", json_data["msgArray"][0]["o"])
print("成交 :", json_data["msgArray"][0]["z"])

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("台股即時股價資料")

# 取得需要的 URL
SESSION_URL = "http://mis.twse.com.tw/stock/index.jsp"
STOCKINFO_URL = (
    "http://mis.twse.com.tw/stock/api/getStockInfo.jsp?ex_ch={stock_id}&_={time}"
)


def get_realtime_quote(stockNo, ex="tse"):
    req = requests.Session()
    req.get(SESSION_URL)

    stock_id = "{}_{}.tw".format(ex, stockNo)

    r = req.get(STOCKINFO_URL.format(stock_id=stock_id, time=int(time.time()) * 1000))

    try:
        return r.json()  # 把JSON字串解析成Python物件 ~~ data = json.loads(r.text)
    except json.decoder.JSONDecodeError:
        return {"rtmessage": "json decode error", "rtcode": "5000"}


print(get_realtime_quote("2330"))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# yearurl.py
def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2019"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
for i in range(1, 13):  # 取1到12數字
    url_twse = urlbase + twodigit(i) + urltail  # 組合網址
    print(url_twse)


# stockmonth.py
def convertDate(date):  # 轉捔民國日期為西元:108/01/01->20190101
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

filepath = "stockmonth01.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    url_twse = "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20190101&stockNo=2317&_=1521363562193"
    res = requests.get(url_twse)  # 回傳為json資料
    jdata = json.loads(res.text)  # json解析

    outputfile = open(filepath, "w", newline="", encoding="utf-8")  # 開啟儲存檔案
    outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
    outputwriter.writerow(jdata["fields"])
    for dataline in jdata["data"]:  # 寫入資料
        outputwriter.writerow(dataline)
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
pdstock.plot(kind="line", figsize=(12, 6), x="日期", y=["收盤價", "最低價", "最高價"])  # 繪製統計圖


# stockyear.py
def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:108/01/01->20190101
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2019"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "stockyear2019.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
pdstock.plot(kind="line", figsize=(12, 6), x="日期", y=["收盤價", "最低價", "最高價"])  # 繪製統計圖


# stockyear_plotly.py
def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


from plotly.graph_objs import Scatter, Layout
from plotly.offline import plot

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2019"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "stockyear2019.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
data = [
    Scatter(x=pdstock["日期"], y=pdstock["收盤價"], name="收盤價"),
    Scatter(x=pdstock["日期"], y=pdstock["最低價"], name="最低價"),
    Scatter(x=pdstock["日期"], y=pdstock["最高價"], name="最高價"),
]
plot({"data": data, "layout": Layout(title="2019年個股統計圖")}, auto_open=True)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉換民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "tmp_stockyear2017a.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
pdstock.plot(kind="line", figsize=(12, 6), x="日期", y=["收盤價", "最低價", "最高價"])  # 繪製統計圖

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉換民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

url_twse = "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=20170101&stockNo=2317&_=1521363562193"
filepath = "tmp_stockmonth01.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    res = requests.get(url_twse)  # 回傳為json資料
    jdata = json.loads(res.text)  # json解析

    outputfile = open(filepath, "w", newline="", encoding="utf-8")  # 開啟儲存檔案
    outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
    outputwriter.writerow(jdata["fields"])
    for dataline in jdata["data"]:  # 寫入資料
        outputwriter.writerow(dataline)
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
pdstock.plot(kind="line", figsize=(12, 6), x="日期", y=["收盤價", "最低價", "最高價"])  # 繪製統計圖

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

base_url = "https://www.twse.com.tw"
url = base_url + "/zh/brokerService/brokerServiceAudit"
# https://www.twse.com.tw/brokerService/brokerServiceAudit?showType=list&stkNo=1020&focus=6

items = []
print("爬取總公司: ", url)
r = requests.get(url)
r.encoding = "utf8"
soup = BeautifulSoup(r.text, "lxml")
tag_table = soup.select_one(".grid")  # 找到<table>
rows = tag_table.find_all("tr")  # 找出所有<tr>
for row in rows:
    item = []
    for cell in row.find_all(["td"]):
        txt = cell.text.replace("\n", "").replace("\r", "").strip()
        if txt == "明細":
            new_url = base_url + cell.find("a").get("href")
            print("爬取分公司: ", new_url)
            r2 = requests.get(new_url)
            r2.encoding = "utf8"
            soup2 = BeautifulSoup(r2.text, "lxml")
            tag_table2 = soup2.select_one(".grid.links")  # 找到<table>
            rows2 = tag_table2.find_all("tr")  # 找出所有<tr>
            for row2 in rows2:
                item_branch = []
                for cell2 in row2.find_all("td"):
                    txt = cell2.text.replace("\n", "").replace("\r", "").strip()
                    item_branch.append(txt)
                if item_branch and len(item_branch) == 5:
                    items.append(item_branch)  # 新增分公司
        else:
            item.append(txt)
    if item and len(item) == 5:
        items.append(item)  # 新增總公司
    time.sleep(1)

print("券商總數(總公司+分公司):", len(items))

# 開啟CSV檔案寫入截取的資料

csvfile = "tmp_BrokerBranchs.csv"
with open(csvfile, "w+", newline="", encoding="utf8") as fp:
    writer = csv.writer(fp)
    writer.writerow(["證券商代號", "證券商名稱", "開業日", "地址", "電話"])
    for item in items:
        writer.writerow(item)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 股票資料彙整_YahooFinance
# 股票資料彙整_Yahoo股市

import yfinance as yf

start = datetime.datetime(2024, 1, 1)
end = datetime.datetime(2024, 12, 31)

start = datetime.datetime.now() - datetime.timedelta(days=60)
end = datetime.date.today()

# 直接使用 yfinance 下載資料，不需要 pandas_datareader
df = yf.download("2330.TW", start=start, end=end)
print(df.head())

# ❌ 原本報錯的寫法
# import pandas_datareader as pdr
# df = pdr.DataReader("2330.TW", "yahoo", start, end)

# ✅ 修正後的寫法
# 加上 multi_level_index=False 可讓欄位格式（Open, High, Low, Close, Volume）與舊版 pdr 完全一致
# df = yf.download("2330.TW", start=start, end=end, multi_level_index=False)

df = yf.download("2330.TW", start=start, end=end, multi_level_index=False)
print(df.shape)
print("檢視前幾行\n", df.head())

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

date = "20200820"
url = "https://www.twse.com.tw/fund/T86?response=json&date={}&selectType=ALL"
uu = url.format(date)
get_csv_file_from_website(uu)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

date = "20200820"
url = "https://www.twse.com.tw/fund/T86?response=csv&date={}&selectType=ALL"
r = requests.get(url.format(date))
uu = url.format(date)
get_csv_file_from_website(uu)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

date = "20261103"
url = "https://www.twse.com.tw/fund/T86?response=json&date={}&selectType=ALL"
uu = url.format(date)
print(uu)

r = requests.get(uu)  # 使用 GET 對檔案連結發出請求
# r.encoding = "big5"
r.raise_for_status()

print(r.status_code)
print(r.headers.get("Content-Type"))

if r.status_code == requests.codes.ok:
    content_type = r.headers.get("Content-Type", "")
    print(content_type)
    print(r.text[:300])
    data = r.json()  # 把JSON字串解析成Python物件 ~~ data = json.loads(r.text)
    df = pd.DataFrame(data["data"])
    """ same 多了翻轉, 現在不需要
    json_str = json.dumps(data["data"])
    df = pd.read_json(StringIO(json_str))  # pd讀取JSON字串的寫法
    """
    df.columns = data["fields"]
    print("檢視前幾行\n", df.head())
    df.to_csv("tmp_three_major3.csv", index=False)

else:
    print("HTTP請求錯誤...")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

url = (
    "https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=html&date={}&stockNo={}"
)
date = 20250601
stock_no = 2330  # 2330台積電

print(date, stock_no)
print(url.format(date, stock_no))

# data = pd.read_html(r.text)[0]  # old
data = pd.read_html(url.format(date, stock_no))[0]
data.columns = data.columns.droplevel(0)

csvfile = "bbbtmp_stock_{}_{}.csv".format(stock_no, date)
# to_csv若未指明編碼, 則是 encoding="utf-8", excel開啟會有亂碼
data.to_csv(csvfile, index=False, encoding="utf-8-sig")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 twse SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 其他 金融匯率股票相關 ST")
print("------------------------------------------------------------")  # 60個

# 可用，但無台幣匯率

API_KEY = "fca_live_QiRD4yaE7K1aJQIAfVLojfu8J2KPxSXPYkDxxTzc"
BASE_URL = f"https://api.freecurrencyapi.com/v1/latest?apikey={API_KEY}"

CURRENCIES = ["USD", "CAD", "EUR", "AUD", "CNY"]


def convert_currency(base):
    currencies = ",".join(CURRENCIES)
    url = f"{BASE_URL}&base_currency={base}&currencies={currencies}"
    print(url)
    try:
        response = requests.get(url)
        data = response.json()  # 把JSON字串解析成Python物件 ~~ data = json.loads(response.text)
        return data["data"]
    except:
        print("Invalid currency.")
        return None


print("轉換匯率")

base = "USD"

data = convert_currency(base)

del data[base]

for ticker, value in data.items():
    print(f"{ticker}: {value}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

base_url = "https://www.cbc.gov.tw/tw/"
url = base_url + "lp-645-1.html"
items = []

next_page = True

while next_page:
    print("網址 :", url)
    r = requests.get(url)
    r.encoding = "utf8"
    soup = BeautifulSoup(r.text, "lxml")
    tag_table = soup.find("table", class_="rwd-table")  # 找到<table>
    rows = tag_table.find_all("tr")  # 找出所有<tr>
    for row in rows:
        lst = []
        for cell in row.find_all(["td", "th"]):
            lst.append(cell.text.replace("\n", "").replace("\r", ""))
        items.append(lst)

    # 找尋下一頁按鈕的<a>標籤
    tag_li = soup.find("li", class_="next")
    if tag_li:
        next_page = True
        url = base_url + tag_li.find("a").get("href")
        time.sleep(2)
    else:
        next_page = False

csvfile = "tmp_USxrt.csv"
with open(csvfile, "w+", newline="", encoding="utf-8") as fp:
    writer = csv.writer(fp)
    for item in items:
        writer.writerow(item)

print("---------------")  # 15個

csvfile = "tmp_USxrt.csv"
df = pd.read_csv(csvfile)

df.drop_duplicates(keep=False, inplace=True)
df.to_csv("tmp_USxrt2.csv", index=False, encoding="utf8")
print(df.head())


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("使用 其他 金融匯率股票相關 SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


import csv
import json
import requests

from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "stockyear2017.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
data = [
    Scatter(x=pdstock["日期"], y=pdstock["收盤價"], name="收盤價"),
    Scatter(x=pdstock["日期"], y=pdstock["最低價"], name="最低價"),
    Scatter(x=pdstock["日期"], y=pdstock["最高價"], name="最高價"),
]
plotly.offline.plot({"data": data, "layout": Layout(title="2017年個股統計圖")})  # 以plotly繪圖

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


import requests
import json
import csv
from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "stockyear2017.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
data = [
    Scatter(x=pdstock["日期"], y=pdstock["收盤價"], name="收盤價"),
    Scatter(x=pdstock["日期"], y=pdstock["最低價"], name="最低價"),
    Scatter(x=pdstock["日期"], y=pdstock["最高價"], name="最高價"),
]
plotly.offline.iplot({"data": data, "layout": Layout(title="2017年個股統計圖")})  # 以plotly繪圖

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉捔民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


import requests
import json
import csv
from plotly.graph_objs import Scatter, Layout

plotly.offline.init_notebook_mode(connected=True)

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "tmp_stockyear2017.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
data = [
    Scatter(x=pdstock["日期"], y=pdstock["收盤價"], name="收盤價"),
    Scatter(x=pdstock["日期"], y=pdstock["最低價"], name="最低價"),
    Scatter(x=pdstock["日期"], y=pdstock["最高價"], name="最高價"),
]
plotly.offline.iplot({"data": data, "layout": Layout(title="2017年個股統計圖")})  # 以plotly繪圖

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import csv
import json
import requests
from plotly.graph_objs import Scatter, Layout


def twodigit(n):  # 將數值轉為二位數字串
    if n < 10:
        retstr = "0" + str(n)
    else:
        retstr = str(n)
    return retstr


def convertDate(date):  # 轉換民國日期為西元:106/03/02->20170302
    str1 = str(date)
    yearstr = str1[:3]  # 取出民國年
    realyear = str(int(yearstr) + 1911)  # 轉為西元年
    realdate = realyear + str1[4:6] + str1[7:9]  # 組合日期
    return realdate


plotly.offline.init_notebook_mode(connected=True)

pd.options.mode.chained_assignment = None  # 取消顯示pandas資料重設警告

urlbase = (
    "http://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date=2017"  # 網址前半
)
urltail = "01&stockNo=2317&_=1521363562193"  # 網址後半
filepath = "tmp_stockyear2017b.csv"

if not os.path.isfile(filepath):  # 如果檔案不存在就建立檔案
    for i in range(1, 13):  # 取1到12數字
        url_twse = urlbase + twodigit(i) + urltail  # 組合網址
        res = requests.get(url_twse)  # 回傳為json資料
        jdata = json.loads(res.text)  # json解析

        outputfile = open(filepath, "a", newline="", encoding="utf-8")  # 開啟儲存檔案
        outputwriter = csv.writer(outputfile)  # 以csv格式寫入檔案
        if i == 1:  # 若是1月就寫入欄位名稱
            outputwriter.writerow(jdata["fields"])
        for dataline in jdata["data"]:  # 逐月寫入資料
            outputwriter.writerow(dataline)
        time.sleep(0.5)  # 延遲0.5秒,否則有時會有錯誤
    outputfile.close()  # 關閉檔案

pdstock = pd.read_csv(filepath, encoding="utf-8")  # 以pandas讀取檔案
for i in range(len(pdstock["日期"])):  # 轉換日期式為西元年格式
    pdstock["日期"][i] = convertDate(pdstock["日期"][i])
pdstock["日期"] = pd.to_datetime(pdstock["日期"])  # 轉換日期欄位為日期格式
data = [
    Scatter(x=pdstock["日期"], y=pdstock["收盤價"], name="收盤價"),
    Scatter(x=pdstock["日期"], y=pdstock["最低價"], name="最低價"),
    Scatter(x=pdstock["日期"], y=pdstock["最高價"], name="最高價"),
]
plotly.offline.iplot({"data": data, "layout": Layout(title="2017年個股統計圖")})  # 以plotly繪圖

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("作業完成")
print("------------------------------------------------------------")  # 60個
sys.exit()

print("------------------------------------------------------------")  # 60個

# 6060
print("------------------------------------------------------------")  # 60個
# 3030
print("------------------------------")  # 30個
# 1515
print("---------------")  # 15個

# 練習 - 股票資料彙整_Yahoo股市 - 問題

page = 1
url = "https://tw.stock.yahoo.com/s/list.php?c=tse&pid=" + str(page)
url

"""
目標:

使用 Pandas，抓取上述 url 網頁中的股價資料
將股票代號與名稱區隔為不同的欄位
將資料儲存為 Excel 檔案
須注意個欄位的格式，數字欄位的儲存格式應該為數字
重排欄位順序為:
"市場別", "股票代號", "股票名稱", "日期", "時間", 
"成交",   "買進",     "賣出",     "漲跌", "張數",
"昨收",   "開盤",     "最高",     "最低"

匯集 Yahoo 股市 page 1~ 5 的資料 (pd.concat)
依據股票代號的前兩碼，做 GroupBy 操作
merge ../data/個股_類別.xls(先解壓縮 個股_類別.rar) 中的資料之後，做 GroupBy 操作
"""
# 股票資料彙整_Yahoo股市

# 目標資料來源:
# https://tw.stock.yahoo.com/s/list.php?c=tse&pid=1

# 抓取網頁資料


def get_yahoo_page_html(url):
    html = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.143 Safari/537.36"
        },
    )
    return html.text


def getDataOnePage(html):
    targetTableIndex = 0
    table = pd.read_html(
        html,
        attrs={
            "border": "1",
            "cellspacing": "0",
            "cellpadding": "2",
            "bgcolor": "#ffffff",
        },
        header=0,
    )[targetTableIndex]

    return table


def getDataOnePageTSE(page):
    url = "https://tw.stock.yahoo.com/s/list.php?c=tse&pid=" + str(page)
    return getDataOnePage(html=get_yahoo_page_html(url))


# 抓第一頁的資料
df = getDataOnePageTSE(1)

cc = df.tail()
print(cc)

df.to_excel("tmp_stock.xlsx")

# 修整 DataFrame中的資料


def fixTable(marketType, table, theDate=datetime.date.today()):
    fixedTable = table

    # Drop
    fixedTable.drop(["選擇", "凱基證券下單"], axis=1, inplace=True)
    fixedTable.dropna(axis=0, how="all", inplace=True)

    # fill missing data
    fixedTable["股票代號名稱"] = fixedTable["股票代號"]
    fixedTable["股票代號"] = fixedTable["股票代號名稱"].map(lambda x: x.split()[0])
    fixedTable["股票名稱"] = fixedTable["股票代號名稱"].map(lambda x: x.split()[1])
    fixedTable["日期"] = theDate
    fixedTable["市場別"] = marketType

    # data type
    fixedTable.replace("－", np.nan, inplace=True)

    fixedTable["股票代號"] = fixedTable["股票代號"].astype(str)
    fixedTable["時間"] = fixedTable["時間"].astype(datetime.time)
    fixedTable[["成交", "買進", "賣出", "張數", "昨收", "開盤", "最高", "最低"]] = fixedTable[
        ["成交", "買進", "賣出", "張數", "昨收", "開盤", "最高", "最低"]
    ].astype(float)

    fixedTable["漲跌"] = fixedTable["成交"] - fixedTable["昨收"]
    fixedTable["漲跌"] = fixedTable["漲跌"].map(lambda x: round(x, 2))

    # sort
    #     fixedTable.sort_values(by = "股票代號", inplace = True)

    # indexing
    fixedTable.index = pd.Series(range(len(fixedTable)))
    fixedTable.index.name = "項次"
    fixedTable = fixedTable.reindex(
        columns=[
            "市場別",
            "股票代號",
            "股票名稱",
            "日期",
            "時間",
            "成交",
            "買進",
            "賣出",
            "漲跌",
            "張數",
            "昨收",
            "開盤",
            "最高",
            "最低",
        ]
    )

    return fixedTable


df1 = fixTable("TSE", df)

cc = df1.tail()
print(cc)

# 彙整 Yahoo 股市 page 1~ 5 的資料

# 抓第一頁~第五頁的資料
dfs = map(lambda p: fixTable("TSE", getDataOnePageTSE(p)), range(1, 6))

# Append 在一起
df = pd.concat(dfs)
len(df)

# 1000

df.index = pd.Index(range(len(df)))  # 重新編排 row index 編號
df = df[df["股票代號"].str.len() <= 4]  # 濾除 權證 資料

cc = df.tail()
print(cc)

# 抓取 類股 資料

df_類股 = pd.read_excel("..\\data\個股_類別.xls")  # 需先解壓縮 個股_類別.rar

cc = df_類股.tail()
print(cc)

# Merge

mdf = df.merge(df_類股, left_on="股票代號", right_on="個股_代號", how="left")  # merge
mdf = mdf.drop(["市場別_ID", "個股_代號", "個股_名稱"], axis=1)  # drop 多於的欄位

cc = mdf.tail()
print(cc)

# GroupBy

# 各類股有多少支個股
mdf.groupby(["類股_名稱"]).size().sort_index()


# 各類股 平均股價
mdf.groupby(["類股_名稱"])["成交"].mean().sort_index()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 從台灣證券交易所 下載股價資料


def crawl_data(date, symbol):
    print("下載股價, 從台灣證券交易所")
    url = (
        "https://www.twse.com.tw/exchangeReport/MI_INDEX?response=csv&date="
        + date
        + "&type=ALL"
    )
    print(url)
    response = requests.get(url)

    df = df.drop(columns=["Unnamed: 16"])
    filter_df = df[df["證券代號"] == symbol]
    filter_df.insert(0, "日期", date)
    df_columns = filter_df.columns
    return list(filter_df.iloc[0]), filter_df.columns


print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個
print("df語法 與 畫圖 ST")
print("------------------------------------------------------------")  # 60個

# 做不等大的子圖 ST

fig = plt.figure(num="matplotlib 02", figsize=(8, 8))

grid = plt.GridSpec(12, 10, wspace=0.5, hspace=0.5)

ax1 = fig.add_subplot(grid[0:8, 0:12])  # 設置K線圖的尺寸

data = [1, 2, 3, 4, 5]
ax1.plot(range(len(data)), data, color="red", lw=2, label="資料1")

plt.title("做不等大的子圖")
plt.ylabel("y縱軸標題")
plt.legend(loc="best")
ax1.set_xticks([])  # 日期標注在下圖中，故清空此處x軸刻度
ax1.set_xticklabels([])  # 日期標注在下圖中，故清空此處x軸

data_volume = [3, 2, 1, 4, 6]
# 繪制成交量
ax2 = fig.add_subplot(grid[8:10, 0:12])  # 設置成交量圖形尺寸
# ax2.bar(data_volume, color = "r")                    # 繪制紅色柱狀圖
# ax2.bar(data_volume, color = "g")                    # 繪制綠色柱狀圖
plt.xticks(rotation=30)
plt.xlabel("日期")

# 修改橫軸日期標注
date_list = [1, 2, 3, 4, 5]  # ohlc.index.tolist()           # 獲取日期列表
xticks_len = round(len(date_list) / (len(ax2.get_xticks()) - 1))  # 獲取默認橫軸標注的間隔
xticks_num = range(0, len(date_list), xticks_len)  # 生成橫軸標注位置列表
xticks_str = list(map(lambda x: date_list[int(x)], xticks_num))  # 生成正在標注日期列表
ax2.set_xticks(xticks_num)  # 設置橫軸標注位置
ax2.set_xticklabels(xticks_str)  # 設置橫軸標注日期

show()

# 做不等大的子圖 SP

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 開始時間 為 60天前
start = datetime.datetime.now() - datetime.timedelta(days=60)

# 結束時間 為 現在
end = datetime.date.today()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(12, 8), dpi=100)

# ax1.set_title("開盤價、收盤價 ( " + df["date"][0] + " ~ " + df["date"][-1] + " )")
ax1.set_title("開盤價、收盤價")
# ax1.set_title("K 線圖")

# 畫子圖(ax1)
ax1.plot(day, openprice, "s-", color="r", label="開盤價")
ax1.legend(loc="best")
ax1.grid(True)

# 畫子圖(ax2)
ax2.plot(day, close, "o-", color="g", label="收盤價")
ax2.legend(loc="best")
ax2.set_xticks(range(0, len(day), 5))
ax2.set_xticklabels(day[::5])
ax2.grid(True)

show()

print("------------------------------------------------------------")  # 60個

# 僅df語法

# syntax sort_values
price_df = price_df.sort_values("date")

# 建立欄位
price_df["adj_factor"] = 1.0

# syntax
# 添加必要的欄位
sp500_data = sp500_data.reset_index()  # 重設索引，將日期移到普通欄位
sp500_data["date"] = sp500_data["Date"]  # 添加 "date" 欄位

# 移除原本的 "Datetime" 欄位
sp500_data = sp500_data.drop(columns=["Date"])

# 將所有欄位名稱轉為小寫，以符合 FeatureEngineer 的預期格式
sp500_data.columns = [col.lower() for col in sp500_data.columns]

# 添加必要的欄位
sp500_data = sp500_data.reset_index()  # 重設索引，將日期移到普通欄位
sp500_data["date"] = sp500_data["Datetime"]  # 添加 "date" 欄位
sp500_data["tic"] = "^GSPC"  # 添加 "tic" 欄位，這裡 "^GSPC" 是 S&P 500 的代號

# 移除原本的 "Datetime" 欄位
sp500_data = sp500_data.drop(columns=["Datetime"])

# 將所有欄位名稱轉為小寫，以符合 FeatureEngineer 的預期格式
sp500_data.columns = [col.lower() for col in sp500_data.columns]

print("檢視前幾行\n", sp500_data.head())

print("------------------------------")  # 30個

# 頻率轉換、合併多個表格

# 下載每日股價

# 台泥 1101

print("轉換為月頻率")
df_quote_new = df_quote.resample("ME").mean()
print(df_quote_new)

print("讀取月營收資料")
df_monthly_sales = pd.read_csv("./data/stock_monthly_sales.csv")

print("檢視前幾行\n", df_monthly_sales.head())

print("轉換日期格式")
df_quote_new = df_quote.reset_index()

print("合併2個表格")

# 轉換日期資料型態，讓2個表格的日期資料型態一致
df_monthly_sales["年月"] = df_monthly_sales["年月"].astype("str")

# 合併2個表格
df = pd.merge(
    left=df_monthly_sales,
    right=df_quote_new,
    left_on="年月",
    right_on="Date",
    how="inner",
)

# 欄位改名
df.rename({"單月營收": "sales"}, axis=1, inplace=True)  # df修改欄位名稱
print(df)

print("計算股價與月營收關聯度")

cc = df[["sales", "Adj Close"]].corr()  # 相關係數
cc = df[["sales", "Adj Close"]].corr()  # 相關係數
print(cc)
print(cc)

df = pd.merge(
    left=df_monthly_sales,
    right=df_quote_new,
    left_on="年月",
    right_on="Date",
    how="inner",
)

syntax
df = df[["Date", "單月營收", "Adj Close"]]  # 取出部分欄位

df.rename({"單月營收": "sales"}, axis=1, inplace=True)  # df修改欄位名稱

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("df語法 與 畫圖 SP")
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

json.loads()  # 字串 -> Python物件
json.dumps()  # Python物件 -> 字串


# 2. 建立一個偽裝成一般瀏覽器的請求（防止被部分防毒軟體或公司網路當成惡意爬蟲阻擋）
req = urllib.request.Request(
    url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" 目前網站有擋，改成讀取本地檔案
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
}
resp = requests.get(url, headers=headers)
print(resp.url)
print(resp.status_code)
print(resp.text[:1000])
print(resp.headers.get("Content-Type"))
with open("page.html", "w", encoding="utf-8") as f:
    f.write(resp.text)
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import requests
import json

stock = "2330"
date = "202009"
address = f"https://www.twse.com.tw/exchangeReport/STOCK_DAY?response=json&date={date}&stockNo={stock}"

# 取得資料
response = requests.get(address)
# 解析
# 有幾個部分：stat, date, title, fields, data, notes
data = response.text  # 這是json格式的資料
a_json = json.loads(data)  # 轉成dict
print(a_json)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import requests
import pandas
from io import StringIO

# 資料說明：https://data.gov.tw/dataset/11549
# API位置
address = "http://www.twse.com.tw/exchangeReport/STOCK_DAY_ALL?response=open_data"

# 取得資料
response = requests.get(address)

# 解析
data = response.text
mystr = StringIO(data)
df = pandas.read_csv(mystr, header=None)

# 建立新dataframe
new_headers = df.iloc[0]  # 第一行當作header
df = df[1:]  # 拿掉第一行的資料
df.columns = new_headers  # 設定資料欄位的名稱
print(df)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
pandas_datareader 已經徹底停用並移除了內建的 yahoo 資料來源，
所以只要呼叫 pdr.DataReader(..., "yahoo", ...)
就會直接觸發 NotImplementedError。
"""

# 用 yfinance 讀取公司資料

import yfinance as yf

start = datetime.datetime(2026, 8, 1)
end = datetime.datetime(2026, 9, 1)

df = yf.download("2330.TW", start=start, end=end, multi_level_index=False)
print(df.shape)
print("檢視前幾行\n", df.head())

print("------------------------------------------------------------")  # 60個

import yfinance as yf

from pandas_datareader import data  # 抓股票資料
from bokeh.plotting import figure, show, output_file  # 畫圖
from bokeh.embed import components  # 獲取 bokeh plot 的 HTML components
from bokeh.resources import CDN  # 獲取 BokehJS code、CSS resources

start = datetime.datetime(2018, 8, 1)
end = datetime.datetime(2019, 8, 7)

# 廢棄使用
# df = data.DataReader(name='0050.TW', data_source='yahoo', start=start, end=end)


df = yf.download("0050.TW", start=start, end=end, multi_level_index=False)
print(df.shape)
print("檢視前幾行\n", df.head())


def incr_decr(c, o):
    if c > o:
        value = "Increase"
    elif c < o:
        value = "Decrease"
    else:
        value = "Equal"
    return value


df["Status"] = [incr_decr(c, o) for c, o in zip(df.Close, df.Open)]

# 將 y 和 height 也分別新增一欄
df["Middle"] = (df.Close + df.Open) / 2
df["Height"] = abs(df.Close - df.Open)

# 新增季線、5日線
df["mean_60"] = df["Close"].rolling(60).mean()
df["mean_5"] = df["Close"].rolling(5).mean()


p = figure(x_axis_type="datetime", width=1000, height=300, sizing_mode="scale_width")
p.title.text = "CandleStick Chart"
p.grid.grid_line_alpha = 0.3

# 繪製長方體時 width 以毫秒 (ms) 為單位
hours_12 = 12 * 60 * 60 * 1000

# 畫上下影線: segment(X start, Y start, X end, Y end)
p.segment(df.index, df.High, df.index, df.Low, color="black")

# 畫橫線: 收盤開盤同價位
p.dash(
    df.index[df.Status == "Equal"],
    df.Middle[df.Status == "Equal"],
    size=12,
    line_color="black",
)

# 畫 K 線: Taiwan style
p.rect(
    df.index[df.Status == "Increase"],
    df.Middle[df.Status == "Increase"],
    hours_12,
    df.Height[df.Status == "Increase"],
    line_color="black",
    fill_color="red",
)

p.rect(
    df.index[df.Status == "Decrease"],
    df.Middle[df.Status == "Decrease"],
    hours_12,
    df.Height[df.Status == "Decrease"],
    line_color="black",
    fill_color="green",
)

# p.line(df.index, df.mean_60, color='green', legend='季線')
# p.line(df.index, df.mean_5, color='brown', legend='周線')
p.line(df.index, df.mean_60, color="green")
p.line(df.index, df.mean_5, color="brown")

show(p)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

import pandas_datareader.data as web
from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    df = web.DataReader("^DJI", "yahoo", datetime(2016, 1, 1))
    df.sort_index(ascending=False)
    df[["Open", "High", "Low", "Close", "Volume"]].to_csv(
        "static/data.csv", date_format="%d-%b-%y"
    )
    return render_template("index.html", symbol="Dow Jones Index")


@app.route("/<symbol>")
def draw(symbol):
    df = web.DataReader(symbol, "yahoo", datetime(2016, 1, 1))
    df.sort_index(ascending=False)
    df[["Open", "High", "Low", "Close", "Volume"]].to_csv(
        "static/data.csv", date_format="%d-%b-%y"
    )
    return render_template("index.html", symbol=symbol)


# ------------------------------------------------------------  # 60個

import pandas_datareader.data as web
from datetime import datetime
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    df = web.DataReader("^DJI", "yahoo", datetime(2016, 1, 1))
    return df.to_html()


@app.route("/<symbol>")
def prices(symbol):
    df = web.DataReader(symbol, "yahoo", datetime(2016, 1, 1))
    return df.to_html()


# ------------------------------------------------------------  # 60個

import pandas_datareader.data as web
from datetime import datetime
from bottle import route, run, template, get, static_file


# Static Routes
@get("/static/<filepath:re:.*\.csv>")
def csv(filepath):
    return static_file(filepath, root="static")


@route("/")
def index():
    df = web.DataReader("^DJI", "yahoo", datetime(2016, 1, 1))
    df.sort_index(ascending=False)
    df[["Open", "High", "Low", "Close", "Volume"]].to_csv(
        "static/data.csv", date_format="%d-%b-%y"
    )
    return template("index", name="Dow Jones Index")


run(host="localhost", port="9999")

# ------------------------------------------------------------  # 60個

"""techanjs URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/1.11/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  url(r'^$', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  url(r'^$', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.conf.urls import url, include
    2. Add a URL to urlpatterns:  url(r'^blog/', include('blog.urls'))
"""
from django.conf.urls import url
from django.contrib import admin
from django.shortcuts import render

import pandas_datareader.data as web
from datetime import datetime


def index(request):
    df = web.DataReader("^DJI", "yahoo", datetime(2016, 1, 1))
    df.sort_index(ascending=False)
    df[["Open", "High", "Low", "Close", "Volume"]].to_csv(
        "static/data.csv", date_format="%d-%b-%y"
    )
    return render(request, "index.html", {"symbol": "Dow Jones Index"})


def draw(request, symbol):
    df = web.DataReader(symbol, "yahoo", datetime(2016, 1, 1))
    df.sort_index(ascending=False)
    df[["Open", "High", "Low", "Close", "Volume"]].to_csv(
        "static/data.csv", date_format="%d-%b-%y"
    )
    return render(request, "index.html", locals())


urlpatterns = [
    url(r"^admin/", admin.site.urls),
    url(r"^$", index),
    url(r"^(?P<symbol>\w+)$", draw),
]

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# df轉 excel
df.to_excel("Yahoo Finance{0}.xlsx".format(""))


# plt.ylim(88, 93)
# plt.yticks([88, 89, 90, 91, 92, 93])
