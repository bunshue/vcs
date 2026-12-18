import sys
import requests

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from bs4 import BeautifulSoup
import urllib.parse
import html5lib


# 無參數
def get_html_data1(url):
    print("取得網頁資料: ", url)
    resp = requests.get(url)
    # 檢查 HTTP 回應碼是否為 requests.codes.ok(200)
    if resp.status_code != requests.codes.ok:
        print("讀取網頁資料錯誤, url: ", resp.url)
        return None
    else:
        return resp


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("統一發票號碼 方法一")

import xml.etree.cElementTree as ET

# import xml.etree.ElementTree as ET  看起來一樣

url = "http://invoice.etax.nat.gov.tw/invoice.xml"  # 統一發票中獎號碼
html_data = get_html_data1(url)
if html_data:
    print("擷取網頁資料 OK")
    # print(html_data.text)
else:
    print("無法取得網頁資料")
    sys.exit()

# print(html_data.text)
tree = ET.fromstring(html_data.text)
print(tree)
print("根目錄標籤：" + tree.tag)
print("根目錄屬性：" + str(tree.attrib))
print("根目錄值：" + str(tree.text))

item = tree[0].find("item")
print("find 方法：" + item[0].text)

items = tree[0].findall("item")
print("findall 方法：" + items[0][0].text)

items = list(tree.iter(tag="item"))
print("iter 方法：" + items[0][0].text)

print("--------")

ret = {}
url = "http://invoice.etax.nat.gov.tw/invoice.xml"  # 統一發票中獎號碼
html_data = get_html_data1(url)
if html_data:
    print("擷取網頁資料 OK")
    # print(html_data.text)
else:
    print("無法取得網頁資料")
    sys.exit()

# print(html_data.text)
tree = ET.fromstring(html_data.text)  # 解析XML
items = list(tree.iter(tag="item"))  # 取得item標籤內容
title = items[0][0].text  # 期別
ret["title"] = title + "月"
ptext = items[0][3].text  # 中獎號碼
ptext = ptext.replace("<p>", "")
plist = ptext.split("</p>")
for i in range(len(plist) - 1):
    tlist = plist[i].split("：")
    ret[tlist[0]] = tlist[1]
print(ret)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("統一發票號碼 方法二")

url = "https://invoice.etax.nat.gov.tw/index.html"
# 取得網頁html
web = get_html_data1(url)
# 設置編碼，避免中文亂碼
web.encoding = "utf-8"

from bs4 import BeautifulSoup

# 轉換成標籤樹
tree = BeautifulSoup(web.text, "html.parser")
# 取出開獎月份
issue = tree.select(".carousel-item")[0].getText()
print(issue)
# 取出中獎號碼陣列
winlist = tree.select(".container-fluid")[0].select(".etw-tbiggest")
# 特別獎
nss = winlist[0].getText()
# 特獎
ns = winlist[1].getText()
# 頭獎
n1 = [winlist[2].getText()[-8:], winlist[3].getText()[-8:], winlist[4].getText()[-8:]]
print("特別獎:\n" + "　　" + nss + "\n")
print("特獎:\n" + "　　" + ns + "\n")
print("頭獎:")
for j in n1:
    print("　　" + j)
print("\n")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" 統一發票

# tree1

try:
    import xml.etree.cElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET

content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
tree = ET.fromstring(content.text)

print("根目錄標籤：" + tree.tag)
print("根目錄屬性：" + str(tree.attrib))
print("根目錄值：" + str(tree.text))

print("------------------------------------------------------------")  # 60個

# tree2

try:
    import xml.etree.cElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET

content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
tree = ET.fromstring(content.text)

item = tree[0].find("item")
print("find 方法：" + item[0].text)

items = tree[0].findall("item")
print("findall 方法：" + items[0][0].text)

items = list(tree.iter(tag="item"))
print("iter 方法：" + items[0][0].text)

print("------------------------------------------------------------")  # 60個

try:
    import xml.etree.cElementTree as ET
except ImportError:
    import xml.etree.ElementTree as ET



        try:
            content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
            tree = ET.fromstring(content.text)
            items = list(tree.iter(tag="item"))  # 取得item標籤內容
            ptext = items[0][2].text  # 中獎號碼
            ptext = ptext.replace("<p>", "").replace("</p>", "")
            temlist = ptext.split("：")
            prizelist = []  # 特別獎或特獎後三碼
            prizelist.append(temlist[1][5:8])
            prizelist.append(temlist[2][5:8])
            for i in range(3):  # 頭獎後三碼
                prizelist.append(temlist[3][9 * i + 5 : 9 * i + 8])
            sixlist = temlist[4].split("、")  # 增開六獎
            for i in range(len(sixlist)):
                prizelist.append(sixlist[i])
            if mtext in prizelist:
                message = "符合某獎項後三碼，請自行核對發票前五碼！\n\n"
                message += monoNum(0)
            else:
                message = "很可惜，未中獎。請輸入下一張發票最後三碼。"
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text=message))
        except:
            line_bot_api.reply_message(
                event.reply_token, TextSendMessage(text="讀取發票號碼發生錯誤！")
            )



def monoNum(n):
    content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
    tree = ET.fromstring(content.text)  # 解析XML
    items = list(tree.iter(tag="item"))  # 取得item標籤內容
    title = items[n][0].text  # 期別
    ptext = items[n][2].text  # 中獎號碼
    ptext = ptext.replace("<p>", "").replace("</p>", "\n")
    return title + "月\n" + ptext[:-1]  # ptext[:-1]為移除最後一個\n

"""

print("------------------------------------------------------------")  # 60個

import requests
import xml.etree.cElementTree as ET


def showCurrent():
    try:
        content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
        tree = ET.fromstring(content.text)  # 解析XML
        items = list(tree.iter(tag="item"))  # 取得item標籤內容
        print("期別0 :", items[0][0].text)
        print("網址0 :", items[0][1].text)
        print("時間0 :", items[0][2].text)
        print("號碼0 :", items[0][3].text)
        print("期別1 :", items[1][0].text)
        print("網址1 :", items[1][1].text)
        print("時間1 :", items[1][2].text)
        print("號碼1 :", items[1][3].text)
        print("期別2 :", items[2][0].text)
        print("網址2 :", items[2][1].text)
        print("時間2 :", items[2][2].text)
        print("號碼2 :", items[2][3].text)
        print("期別3 :", items[3][0].text)
        print("網址3 :", items[3][1].text)
        print("時間3 :", items[3][2].text)
        print("號碼3 :", items[3][3].text)

        title = items[0][0].text  # 期別
        print("期別 :", title)
        ptext = items[0][3].text  # 中獎號碼
        print("號碼 :", ptext)
        ptext = ptext.replace("<p>", "").replace("</p>", "\n")
        message = title + "月\n" + ptext[:-1]  # ptext[:-1]為移除最後一個\n
        print("message :", message)
        print("號碼 :", ptext)
    except:
        print("讀取發票號碼發生錯誤！")


def showOld():
    try:
        content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
        tree = ET.fromstring(content.text)  # 解析XML
        items = list(tree.iter(tag="item"))  # 取得item標籤內容
        message = ""
        for i in range(1, 3):
            title = items[i][0].text  # 期別
            ptext = items[i][2].text  # 中獎號碼
            ptext = ptext.replace("<p>", "").replace("</p>", "\n")
            message = message + title + "月\n" + ptext + "\n"
        message = message[:-2]
    except:
        print("讀取發票號碼發生錯誤！")


def show3digit(mtext, userid):
    try:
        content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
        tree = ET.fromstring(content.text)
        items = list(tree.iter(tag="item"))  # 取得item標籤內容
        ptext = items[0][2].text  # 中獎號碼
        ptext = ptext.replace("<p>", "").replace("</p>", "")
        temlist = ptext.split("：")
        prizelist = []  # 特別獎或特獎後三碼
        prizelist.append(temlist[1][5:8])
        prizelist.append(temlist[2][5:8])
        prize6list1 = []  # 頭獎後三碼六獎中獎號碼
        for i in range(3):
            prize6list1.append(temlist[3][9 * i + 5 : 9 * i + 8])
        prize6list2 = temlist[4].split("、")  # 增開六獎
        sql_cmd = "update users set state='no', digit3='no' where uid='" + userid + "'"
        db.engine.execute(sql_cmd)
        if mtext in prizelist:
            message = "符合特別獎或特獎後三碼，請繼續輸入發票前五碼！"
            sql_cmd = (
                "update users set state='special', digit3='"
                + mtext
                + "' where uid='"
                + userid
                + "'"
            )
            db.engine.execute(sql_cmd)
        elif mtext in prize6list1:
            message = "恭喜！至少中六獎，請繼續輸入發票前五碼！"
            sql_cmd = (
                "update users set state='head', digit3='"
                + mtext
                + "' where uid='"
                + userid
                + "'"
            )
            db.engine.execute(sql_cmd)
        elif mtext in prize6list2:
            message = "恭喜！此張發票中了六獎！"
        else:
            message = "很可惜，未中獎。請輸入下一張發票最後三碼。"
    except:
        print("讀取發票號碼發生錯誤！")


def show5digit(mtext, userid, mode, digit3):
    try:
        sql_cmd = "select * from users where uid='" + userid + "'"
        if mode == "no":
            print("請先輸入發票最後三碼！")
        else:
            try:
                content = requests.get("http://invoice.etax.nat.gov.tw/invoice.xml")
                tree = ET.fromstring(content.text)  # 解析DOM
                items = list(tree.iter(tag="item"))  # 取得item標籤內容
                ptext = items[0][2].text  # 中獎號碼
                ptext = ptext.replace("<p>", "").replace("</p>", "")
                temlist = ptext.split("：")
                special1 = temlist[1][0:5]  # 特別獎前五碼
                special2 = temlist[2][0:5]  # 特獎前五碼
                prizehead = []  # 頭獎
                for i in range(3):
                    prizehead.append(temlist[3][9 * i : 9 * i + 8])
                sflag = False  # 記錄是否中特別獎或特獎
                if mode == "special" and mtext == special1:
                    message = "恭喜！此張發票中了特別獎！"
                    sflag = True
                elif mode == "special" and mtext == special2:
                    message = "恭喜！此張發票中了特獎！"
                    sflag = True
                if mode == "special" and sflag == False:
                    message = "很可惜，未中獎。請輸入下一張發票最後三碼。"
                elif mode == "head" and sflag == False:
                    for i in range(3):
                        if digit3 == prizehead[i][5:8]:
                            pnumber = prizehead[i]  # 中獎的頭獎號碼
                            break
                    if mtext == pnumber[:5]:
                        message = "恭喜！此張發票中了頭獎！"
                    elif mtext[1:5] == pnumber[1:5]:
                        message = "恭喜！此張發票中了二獎！"
                    elif mtext[2:5] == pnumber[2:5]:
                        message = "恭喜！此張發票中了三獎！"
                    elif mtext[3:5] == pnumber[3:5]:
                        message = "恭喜！此張發票中了四獎！"
                    elif mtext[4] == pnumber[4]:
                        message = "恭喜！此張發票中了五獎！"
                    else:
                        message = "恭喜！此張發票中了六獎！"
                print(message)
            except:
                print("讀取發票號碼發生錯誤！")
    except:
        sql_cmd = (
            "update users set set state='no', digit3='no' where uid='" + userid + "'"
        )
        db.engine.execute(sql_cmd)
        print("模式文字檔讀取錯誤！")


print("\n顯示本期中獎號碼")
showCurrent()

"""
print('\n顯示前期中獎號碼')
showOld()
"""

"""
    elif len(mtext) == 3 and mtext.isdigit():
        show3digit(mtext, userid)

    elif len(mtext) == 5 and mtext.isdigit():
        show5digit(mtext, userid, mode, digit3)
"""


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("作業完成")
print("------------------------------------------------------------")  # 60個
sys.exit()

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
