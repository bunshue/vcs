import os
import sys
import time
import json
import random
import requests

print("------------------------------------------------------------")  # 60個

filename = "D:/_git/vcs/_4.python/_data/picture1.jpg"


def line_notify():
    token = "xxxx"
    user_id = "xxxx"

    message = "Hello David! Python LINE Test!"

    url = "https://api.line.me/v2/bot/message/push"

    payload = {"to": user_id, "messages": [{"type": "text", "text": message}]}

    headers = {"Content-Type": "application/json", "Authorization": "Bearer " + token}

    # 無圖片
    response = requests.post(url, headers=headers, json=payload, timeout=15)

    # 包含圖片 NG
    image = open(filename, "rb")  # 以二進位方式開啟圖片
    imageFile = {"imageFile": image}  # 設定圖片資訊
    # 包含圖片
    # response = requests.post(url, headers=headers, json=payload, timeout=15, files=imageFile)

    print(response.text)
    print(response.status_code)


line_notify()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

sys.exit()


def line_notify():
    token = "XXXX"
    user_id = "XXXX"
    message = "Hello David! Python LINE Test!"

    url = "https://notify-api.line.me/api/notify"

    payload = {
        "message": message,
    }
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Authorization": "Bearer " + token,
    }

    response = requests.request("POST", url, headers=headers, data=payload)
    print(response.text)
    print(response.status_code)


if __name__ == "__main__":
    line_notify()
else:
    print("not sending message")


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


"""
一本精通 - LINE BOT 開發技巧


- [Chapter 03 - 開發環境設定＆串接 LINE BOT](ch3)
- [Chapter 04 - 解析 LINE 訊息](ch4)
- [Chapter 05 - 傳送 LINE 訊息的方法](ch5)
- [Chapter 06 - 傳送不同類型的 LINE 訊息](ch6)
- [Chapter 07 - 實作 LINE 氣象機器人](ch7)
- [Chapter 08 - 串接 Dialogflow 打造聊天機器人](ch8)
- [Chapter 09 - 使用 LINE Notify 推播通知](ch9)
- [Chapter 10 - 使用 Google Clud Functions](ch10)


"""

print("------------------------------------------------------------")  # 60個

from flask import Flask

app = Flask(__name__)


@app.route("/<name>")
def home(name):
    return f"<h1>hello {name}</h1>"


app.run()

print("------------------------------------------------------------")  # 60個

from flask import Flask, request

# 載入 LINE Message API 相關函式庫
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        # json 格式化訊息內容
        json_data = json.loads(body)
        access_token = "你的 LINE Channel access token"
        secret = "你的 LINE Channel secret"
        # 確認 token 是否正確
        line_bot_api = LineBotApi(access_token)
        # 確認 secret 是否正確
        handler = WebhookHandler(secret)
        # 加入回傳的 headers
        signature = request.headers["X-Line-Signature"]
        # 綁定訊息回傳的相關資訊
        handler.handle(body, signature)
        # 取得回傳訊息的 Token
        tk = json_data["events"][0]["replyToken"]
        # 取得 LINe 收到的訊息類型
        type = json_data["events"][0]["message"]["type"]
        if type == "text":
            # 取得 LINE 收到的文字訊息
            msg = json_data["events"][0]["message"]["text"]
            # 印出內容
            print(msg)
            reply = msg
        else:
            reply = "你傳的不是文字呦～"
        print(reply)
        # 回傳訊息
        line_bot_api.reply_message(tk, TextSendMessage(reply))
    except:
        # 如果發生錯誤，印出收到的內容
        print(body)
    # 驗證 Webhook 使用，不能省略
    return "OK"


if __name__ == "__main__":
    app.run()

print("------------------------------------------------------------")  # 60個

from flask import Flask
from flask_ngrok import run_with_ngrok

app = Flask(__name__)
run_with_ngrok(app)


@app.route("/<name>")
def home(name):
    return f"<h1>hello {name}</h1>"


app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request

# 載入 LINE Message API 相關函式庫
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        # json 格式化訊息內容
        json_data = json.loads(body)
        access_token = "你的 LINE Channel access token"
        secret = "你的 LINE Channel secret"
        # 確認 token 是否正確
        line_bot_api = LineBotApi(access_token)
        # 確認 secret 是否正確
        handler = WebhookHandler(secret)
        # 加入回傳的 headers
        signature = request.headers["X-Line-Signature"]
        # 綁定訊息回傳的相關資訊
        handler.handle(body, signature)
        # 取得 LINE 收到的文字訊息
        msg = json_data["events"][0]["message"]["text"]
        # 取得回傳訊息的 Token
        tk = json_data["events"][0]["replyToken"]
        # 回傳訊息
        line_bot_api.reply_message(tk, TextSendMessage(msg))
        # 印出內容
        print(msg, tk)
    except:
        # 如果發生錯誤，印出收到的內容
        print(body)
    # 驗證 Webhook 使用，不能省略
    return "OK"


if __name__ == "__main__":
    # 串連 ngrok 服務
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage


def linebot(request):
    try:
        access_token = "你的 LINE Channel access token"
        secret = "你的 LINE Channel secret"
        body = request.get_data(as_text=True)
        json_data = json.loads(body)
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        msg = json_data["events"][0]["message"]["text"]
        tk = json_data["events"][0]["replyToken"]
        line_bot_api.reply_message(tk, TextSendMessage(msg))
        print(msg, tk)
    except:
        print(request.args)
    return "OK"


print("------------------------------------------------------------")  # 60個

# 如果是本機環境不用 flask_ngrok
from flask_ngrok import run_with_ngrok

from flask import Flask, request

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    # 讀取資料 json_data
    body = request.get_data(as_text=True)
    # 轉換成 json 格式 ( 字典格式 )
    json_data = json.loads(body)
    print(json_data)
    return "OK"


if __name__ == "__main__":
    # 如果是本機環境不用 run_with_ngrok(app)
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler

# 載入 TextSendMessage 模組
from linebot.models import TextSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    json_data = json.loads(body)
    print(json_data)
    try:
        line_bot_api = LineBotApi("你的 Channel access token")
        handler = WebhookHandler("你的 LINE Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        # 取得 reply token
        tk = json_data["events"][0]["replyToken"]
        # 取得使用者發送的訊息
        msg = json_data["events"][0]["message"]["text"]
        # 設定回傳同樣的訊息
        text_message = TextSendMessage(text=msg)
        # 回傳訊息
        line_bot_api.reply_message(tk, text_message)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 才需要，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler

# 載入 StickerSendMessage 模組
from linebot.models import StickerSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    json_data = json.loads(body)
    print(json_data)
    try:
        line_bot_api = LineBotApi("你的 Channel access token")
        handler = WebhookHandler("你的 LINE Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        # 取得 reply token
        tk = json_data["events"][0]["replyToken"]
        # 取得 stickerId
        stickerId = json_data["events"][0]["message"]["stickerId"]
        # 取得 packageId
        packageId = json_data["events"][0]["message"]["packageId"]
        # 設定要回傳的表情貼圖
        sticker_message = StickerSendMessage(sticker_id=stickerId, package_id=packageId)
        # 回傳訊息
        line_bot_api.reply_message(tk, sticker_message)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 才需要，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler

# 載入 TextSendMessage 和 ImageSendMessage 模組
from linebot.models import TextSendMessage, ImageSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    json_data = json.loads(body)
    print(json_data)
    try:
        line_bot_api = LineBotApi("你的 Channel access token")
        handler = WebhookHandler("你的 LINE Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        tk = json_data["events"][0]["replyToken"]
        msg = json_data["events"][0]["message"]["text"]
        # 取得對應的圖片，如果沒有取得，會是 False
        img_url = reply_img(msg)
        if img_url:
            # 如果有圖片網址，回傳圖片
            img_message = ImageSendMessage(
                original_content_url=img_url, preview_image_url=img_url
            )
            line_bot_api.reply_message(tk, img_message)
        else:
            # 如果是 False，回傳文字
            text_message = TextSendMessage(text="找不到相關圖片")
            line_bot_api.reply_message(tk, text_message)
    except:
        print("error")
    return "OK"


# 建立回覆圖片的函式
def reply_img(text):
    # 文字對應圖片網址的字典
    img = {
        "皮卡丘": "https://upload.wikimedia.org/wikipedia/en/a/a6/Pok%C3%A9mon_Pikachu_art.png",
        "傑尼龜": "https://upload.wikimedia.org/wikipedia/en/5/59/Pok%C3%A9mon_Squirtle_art.png",
    }
    if text in img:
        return img[text]
    else:
        # 如果找不到對應的圖片，回傳 False
        return False


if __name__ == "__main__":
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler

# 載入 TextSendMessage 和 LocationSendMessage 模組
from linebot.models import TextSendMessage, LocationSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    json_data = json.loads(body)
    print(json_data)
    try:
        line_bot_api = LineBotApi("你的 Channel access token")
        handler = WebhookHandler("你的 LINE Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        tk = json_data["events"][0]["replyToken"]
        msg = json_data["events"][0]["message"]["text"]
        # 取得對應的地址，如果沒有取得，會是 False
        location_dect = reply_location(msg)
        if location_dect:
            # 如果有地點資訊，回傳地點
            location_message = LocationSendMessage(
                title=location_dect["title"],
                address=location_dect["address"],
                latitude=location_dect["latitude"],
                longitude=location_dect["longitude"],
            )
            line_bot_api.reply_message(tk, location_message)
        else:
            # 如果是 False，回傳文字
            text_message = TextSendMessage(text="找不到相關地點")
            line_bot_api.reply_message(tk, text_message)
    except:
        print("error")
    return "OK"


# 建立回覆地點的函式
def reply_location(text):
    # 建立地點與文字對應的字典
    location = {
        "101": {
            "title": "台北 101",
            "address": "110台北市信義區信義路五段7號",
            "latitude": "25.034095712145003",
            "longitude": "121.56489941996108",
        },
        "總統府": {
            "title": "總統府",
            "address": "100台北市中正區重慶南路一段122號",
            "latitude": "25.040319874750914",
            "longitude": "121.51162883484746",
        },
    }
    if text in location:
        return location[text]
    else:
        # 如果找不到對應的地點，回傳 False
        return False


if __name__ == "__main__":
    # Colab 才需要，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

# 載入對應的函式庫
from linebot.models import (
    TextSendMessage,
    StickerSendMessage,
    ImageSendMessage,
    LocationSendMessage,
)


def linebot(request):
    try:
        body = request.get_data(as_text=True)
        # json 格式化收到的訊息
        json_data = json.loads(body)
        line_bot_api = LineBotApi("你的 Channel access token")
        handler = WebhookHandler("你的 Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        # 取得 reply token
        tk = json_data["events"][0]["replyToken"]
        # 取得 message 的類型
        tp = json_data["events"][0]["message"]["type"]
        if tp == "text":
            # 如果是文字類型的訊息，取出文字並對應到 reply_msg 的函式
            msg = reply_msg(json_data["events"][0]["message"]["text"])
            if msg[0] == "text":
                # 如果要回傳的訊息是 text，使用 TextSendMessage 方法
                line_bot_api.reply_message(tk, TextSendMessage(text=msg[1]))
            if msg[0] == "location":
                # 如果要回傳的訊息是 location，使用 LocationSendMessage 方法
                line_bot_api.reply_message(
                    tk,
                    LocationSendMessage(
                        title=msg[1]["title"],
                        address=msg[1]["address"],
                        latitude=msg[1]["latitude"],
                        longitude=msg[1]["longitude"],
                    ),
                )
            if msg[0] == "image":
                # 如果要回傳的訊息是 image，使用 ImageSendMessage 方法
                line_bot_api.reply_message(
                    tk,
                    ImageSendMessage(
                        original_content_url=msg[1], preview_image_url=msg[1]
                    ),
                )
        if tp == "sticker":
            # 如果收到的訊息是表情貼圖
            stickerId = json_data["events"][0]["message"]["stickerId"]  # 取得 stickerId
            packageId = json_data["events"][0]["message"]["packageId"]  # 取得 packageId
            # 使用 StickerSendMessage 方法回傳同樣的表情貼圖
            line_bot_api.reply_message(
                tk, StickerSendMessage(sticker_id=stickerId, package_id=packageId)
            )
        if tp == "location":
            # 如果是收到的訊息是地點資訊
            line_bot_api.reply_message(tk, TextSendMessage(text="好地點！"))
        if tp == "image":
            # 如果是收到的訊息是圖片
            line_bot_api.reply_message(tk, TextSendMessage(text="好圖給讚！"))
        if tp == "audio":
            # 如果是收到的訊息是聲音
            line_bot_api.reply_message(tk, TextSendMessage(text="聲音讚喔～"))
        if tp == "video":
            # 如果是收到的訊息是影片
            line_bot_api.reply_message(tk, TextSendMessage(text="影片內容真是不錯！"))
    except:
        print("error", body)
    return "OK"


# 定義回覆訊息的函式
def reply_msg(text):
    # 客製化回覆文字
    msg_dict = {
        "hi": "Hi! 你好呀～",
        "hello": "Hello World!!!!",
        "你好": "你好呦～",
        "help": "有什麼要幫忙的嗎？",
    }
    # 如果出現特定地點，提供地點資訊
    local_dict = {
        "總統府": {
            "title": "總統府",
            "address": "100台北市中正區重慶南路一段122號",
            "latitude": "25.040319874750914",
            "longitude": "121.51162883484746",
        }
    }
    # 如果出現特定圖片文字，提供圖片網址
    img_dict = {
        "皮卡丘": "https://upload.wikimedia.org/wikipedia/en/a/a6/Pok%C3%A9mon_Pikachu_art.png",
        "傑尼龜": "https://upload.wikimedia.org/wikipedia/en/5/59/Pok%C3%A9mon_Squirtle_art.png",
    }
    # 預設回覆的文字就是收到的訊息
    reply_msg_content = ["text", text]
    if text in msg_dict:
        reply_msg_content = ["text", msg_dict[text.lower()]]
    if text in local_dict:
        reply_msg_content = ["location", local_dict[text.lower()]]
    if text in img_dict:
        reply_msg_content = ["image", img_dict[text.lower()]]
    return reply_msg_content


print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import TextSendMessage

app = Flask(__name__)


@app.route("/")
def home():
    line_bot_api = LineBotApi("你的 access token")
    try:
        # 取得網址的 msg 參數
        msg = request.args.get("msg")
        if msg != None:
            # 如果有 msg 參數，觸發 LINE Message API 的 push_message 方法
            line_bot_api.push_message("你的 User ID", TextSendMessage(text=msg))
            return msg
        else:
            return "OK"
    except:
        print("error")


if __name__ == "__main__":
    # Colab 才需要，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok
from flask import Flask, request
from linebot import LineBotApi, WebhookHandler

# 載入對應的函式庫
from linebot.models import (
    TextSendMessage,
    StickerSendMessage,
    ImageSendMessage,
    LocationSendMessage,
)

app = Flask(__name__)


@app.route("/")
def home():
    line_bot_api = LineBotApi("你的 access token")
    try:
        msg = request.args.get("msg")
        if msg == "1":
            # 如果 msg 等於 1，發送文字訊息
            line_bot_api.push_message("你的 user ID", TextSendMessage(text="hello"))
        elif msg == "2":
            # 如果 msg 等於 2，發送表情貼圖
            line_bot_api.push_message(
                "你的 user ID", StickerSendMessage(package_id=1, sticker_id=2)
            )
        elif msg == "3":
            # 如果 msg 等於 3，發送圖片
            imgurl = "https://upload.wikimedia.org/wikipedia/en/a/a6/Pok%C3%A9mon_Pikachu_art.png"
            line_bot_api.push_message(
                "你的 user ID",
                ImageSendMessage(original_content_url=imgurl, preview_image_url=imgurl),
            )
        elif msg == "4":
            # 如果 msg 等於 4，發送地址資訊
            line_bot_api.push_message(
                "你的 user ID",
                LocationSendMessage(
                    title="總統府",
                    address="100台北市中正區重慶南路一段122號",
                    latitude="25.040319874750914",
                    longitude="121.51162883484746",
                ),
            )
        else:
            msg = "ok"  # 如果沒有 msg 或 msg 不是 1～4，將 msg 設定為 ok
        return msg
    except:
        print("error")


if __name__ == "__main__":
    # Colab 才需要，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler
from linebot.models import (
    TextSendMessage,
    StickerSendMessage,
    ImageSendMessage,
    LocationSendMessage,
)


def pushmsg(request):
    line_bot_api = LineBotApi("你的 access token")
    try:
        msg = request.args.get("msg")
        if msg == "1":
            line_bot_api.push_message("你的 user ID", TextSendMessage(text="hello"))
        elif msg == "2":
            line_bot_api.push_message(
                "你的 user ID", StickerSendMessage(package_id=1, sticker_id=2)
            )
        elif msg == "3":
            imgurl = "https://upload.wikimedia.org/wikipedia/en/a/a6/Pok%C3%A9mon_Pikachu_art.png"
            line_bot_api.push_message(
                "你的 user ID",
                ImageSendMessage(original_content_url=imgurl, preview_image_url=imgurl),
            )
        elif msg == "4":
            line_bot_api.push_message(
                "你的 user ID",
                LocationSendMessage(
                    title="總統府",
                    address="100台北市中正區重慶南路一段122號",
                    latitude="25.040319874750914",
                    longitude="121.51162883484746",
                ),
            )
        else:
            msg = "ok"
        return msg
    except:
        print("error")


print("------------------------------------------------------------")  # 60個

# 設定 request 的 headers，注意前方要有 Bearer
headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

# 設定 request 的 body，必須包含 replyToken 和 messages
body = {"replyToken": replyToken, "messages": [{"type": "text", "text": "hello"}]}

# 向指定網址用 POST 方法發送 request
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/message/reply",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

# 設定 request 的 headers，注意前方要有 Bearer
headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

# 設定 request 的 body，必須包含 to 和 messages
body = {"to": "你的 user ID", "messages": [{"type": "text", "text": "hello"}]}
# 向指定網址用 POST 方法發送 request
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/message/push",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
# 印出得到的結果
print(req.text)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

# 需要額外載入對應的函示庫
from linebot.models import (
    PostbackAction,
    URIAction,
    MessageAction,
    TemplateSendMessage,
    ButtonsTemplate,
)

line_bot_api = LineBotApi("你的 Channel access token")
line_bot_api.push_message(
    "你的 user ID",
    TemplateSendMessage(
        alt_text="ButtonsTemplate",
        template=ButtonsTemplate(
            thumbnail_image_url="https://steam.oxxostudio.tw/download/python/line-template-message-demo.jpg",
            title="OXXO.STUDIO",
            text="這是按鈕樣板",
            actions=[
                PostbackAction(label="postback", data="發送 postback"),
                MessageAction(label="說 hello", text="hello"),
                URIAction(label="前往 STEAM 教育學習網", uri="https://steam.oxxostudio.tw"),
            ],
        ),
    ),
)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

# 需要額外載入對應的函示庫
from linebot.models import MessageAction, TemplateSendMessage, ConfirmTemplate

line_bot_api = LineBotApi("你的 Channel access token")
line_bot_api.push_message(
    "你的 user ID",
    TemplateSendMessage(
        alt_text="ConfirmTemplate",
        template=ConfirmTemplate(
            text="你好嗎？",
            actions=[
                MessageAction(label="好喔", text="好喔"),
                MessageAction(label="好喔", text="不好喔"),
            ],
        ),
    ),
)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

# 需要額外載入對應的函示庫
from linebot.models import (
    MessageAction,
    TemplateSendMessage,
    CarouselTemplate,
    CarouselColumn,
)

line_bot_api = LineBotApi("你的 Channel access token")
line_bot_api.push_message(
    "你的 user ID",
    TemplateSendMessage(
        alt_text="CarouselTemplate",
        template=CarouselTemplate(
            columns=[
                CarouselColumn(
                    thumbnail_image_url="https://steam.oxxostudio.tw/download/python/line-template-message-demo.jpg",
                    title="選單 1",
                    text="說明文字 1",
                    actions=[
                        PostbackAction(label="postback", data="data1"),
                        MessageAction(label="hello", text="hello"),
                        URIAction(label="oxxo.studio", uri="http://oxxo.studio"),
                    ],
                ),
                CarouselColumn(
                    thumbnail_image_url="https://steam.oxxostudio.tw/download/python/line-template-message-demo2.jpg",
                    title="選單 2",
                    text="說明文字 2",
                    actions=[
                        PostbackAction(label="postback", data="data1"),
                        MessageAction(label="hi", text="hi"),
                        URIAction(
                            label="STEAM 教育學習網", uri="https://steam.oxxostudio.tw"
                        ),
                    ],
                ),
            ]
        ),
    ),
)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

# 需要額外載入對應的函示庫
from linebot.models import (
    MessageAction,
    TemplateSendMessage,
    ImageCarouselTemplate,
    ImageCarouselColumn,
)

line_bot_api = LineBotApi("你的 Channel access token")
line_bot_api.push_message(
    "你的 user ID",
    TemplateSendMessage(
        alt_text="ImageCarousel template",
        template=ImageCarouselTemplate(
            columns=[
                ImageCarouselColumn(
                    image_url="https://upload.wikimedia.org/wikipedia/en/a/a6/Pok%C3%A9mon_Pikachu_art.png",
                    action=MessageAction(label="皮卡丘", text="皮卡丘"),
                ),
                ImageCarouselColumn(
                    image_url="https://upload.wikimedia.org/wikipedia/en/5/59/Pok%C3%A9mon_Squirtle_art.png",
                    action=MessageAction(label="傑尼龜", text="傑尼龜"),
                ),
            ]
        ),
    ),
)

print("------------------------------------------------------------")  # 60個


from linebot import LineBotApi, WebhookHandler

# 載入對應的函式庫
from linebot.models import FlexSendMessage, BubbleContainer, ImageComponent

line_bot_api = LineBotApi("你的 Access Token")
# 剛剛 Flex Message 的 JSON 檔案就貼在下方
line_bot_api.push_message(
    "你的 User ID",
    FlexSendMessage(
        alt_text="hello",
        contents={
            "type": "bubble",
            "hero": {
                "type": "image",
                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/01_1_cafe.png",
                "size": "full",
                "aspectRatio": "20:13",
                "aspectMode": "cover",
                "action": {"type": "uri", "uri": "http://linecorp.com/"},
            },
            "body": {
                "type": "box",
                "layout": "vertical",
                "contents": [
                    {
                        "type": "text",
                        "text": "Brown Cafe",
                        "weight": "bold",
                        "size": "xl",
                    },
                    {
                        "type": "box",
                        "layout": "baseline",
                        "margin": "md",
                        "contents": [
                            {
                                "type": "icon",
                                "size": "sm",
                                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/review_gold_star_28.png",
                            },
                            {
                                "type": "icon",
                                "size": "sm",
                                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/review_gold_star_28.png",
                            },
                            {
                                "type": "icon",
                                "size": "sm",
                                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/review_gold_star_28.png",
                            },
                            {
                                "type": "icon",
                                "size": "sm",
                                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/review_gold_star_28.png",
                            },
                            {
                                "type": "icon",
                                "size": "sm",
                                "url": "https://scdn.line-apps.com/n/channel_devcenter/img/fx/review_gray_star_28.png",
                            },
                            {
                                "type": "text",
                                "text": "4.0",
                                "size": "sm",
                                "color": "#999999",
                                "margin": "md",
                                "flex": 0,
                            },
                        ],
                    },
                    {
                        "type": "box",
                        "layout": "vertical",
                        "margin": "lg",
                        "spacing": "sm",
                        "contents": [
                            {
                                "type": "box",
                                "layout": "baseline",
                                "spacing": "sm",
                                "contents": [
                                    {
                                        "type": "text",
                                        "text": "Place",
                                        "color": "#aaaaaa",
                                        "size": "sm",
                                        "flex": 1,
                                    },
                                    {
                                        "type": "text",
                                        "text": "Miraina Tower, 4-1-6 Shinjuku, Tokyo",
                                        "wrap": True,
                                        "color": "#666666",
                                        "size": "sm",
                                        "flex": 5,
                                    },
                                ],
                            },
                            {
                                "type": "box",
                                "layout": "baseline",
                                "spacing": "sm",
                                "contents": [
                                    {
                                        "type": "text",
                                        "text": "Time",
                                        "color": "#aaaaaa",
                                        "size": "sm",
                                        "flex": 1,
                                    },
                                    {
                                        "type": "text",
                                        "text": "10:00 - 23:00",
                                        "wrap": True,
                                        "color": "#666666",
                                        "size": "sm",
                                        "flex": 5,
                                    },
                                ],
                            },
                        ],
                    },
                ],
            },
            "footer": {
                "type": "box",
                "layout": "vertical",
                "spacing": "sm",
                "contents": [
                    {
                        "type": "button",
                        "style": "link",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "CALL",
                            "uri": "https://linecorp.com",
                        },
                    },
                    {
                        "type": "button",
                        "style": "link",
                        "height": "sm",
                        "action": {
                            "type": "uri",
                            "label": "WEBSITE",
                            "uri": "https://linecorp.com",
                        },
                    },
                    {
                        "type": "box",
                        "layout": "vertical",
                        "contents": [],
                        "margin": "sm",
                    },
                ],
                "flex": 0,
            },
        },
    ),
)

print("------------------------------------------------------------")  # 60個

# 設定 headers，輸入你的 Access Token，記得前方要加上「Bearer 」( 有一個空白 )
headers = {
    "Authorization": "Bearer 你的 Access Token",
    "Content-Type": "application/json",
}

body = {
    "size": {"width": 2500, "height": 1686},  # 設定尺寸
    "selected": "true",  # 預設是否顯示
    "name": "Richmenu demo",  # 選單名稱
    "chatBarText": "Richmenu demo",  # 選單在 LINE 顯示的標題
    "areas": [  # 選單內容
        {
            "bounds": {"x": 341, "y": 75, "width": 560, "height": 340},  # 選單位置與大小
            "action": {"type": "message", "text": "電器"},  # 點擊後傳送文字
        },
        {
            "bounds": {"x": 1434, "y": 229, "width": 930, "height": 340},
            "action": {"type": "message", "text": "運動用品"},
        },
        {
            "bounds": {"x": 122, "y": 641, "width": 560, "height": 340},
            "action": {"type": "message", "text": "客服"},
        },
        {
            "bounds": {"x": 1012, "y": 645, "width": 560, "height": 340},
            "action": {"type": "message", "text": "餐廳"},
        },
        {
            "bounds": {"x": 1813, "y": 677, "width": 560, "height": 340},
            "action": {"type": "message", "text": "鞋子"},
        },
        {
            "bounds": {"x": 423, "y": 1203, "width": 560, "height": 340},
            "action": {"type": "message", "text": "美食"},
        },
        {
            "bounds": {"x": 1581, "y": 1133, "width": 560, "height": 340},
            "action": {"type": "message", "text": "衣服"},
        },
    ],
}
# 向指定網址發送 request
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
# 印出得到的結果
print(req.text)


print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

line_bot_api = LineBotApi("你的 Access Token")

# 開啟對應的圖片
with open("demo.jpg", "rb") as f:
    line_bot_api.set_rich_menu_image("你的圖文選單 ID", "image/jpeg", f)

print("------------------------------------------------------------")  # 60個

headers = {"Authorization": "Bearer 你的 Access Token"}

req = requests.request(
    "POST", "https://api.line.me/v2/bot/user/all/richmenu/你的圖文選單 ID", headers=headers
)

print(req.text)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

body = {
    "size": {"width": 2500, "height": 1200},  # 設定尺寸
    "selected": "true",  # 預設是否顯示
    "name": "aaa",  # 選單名稱 ( 別名 Alias Id )
    "chatBarText": "選單 A",  # 選單在 LINE 顯示的標題
    "areas": [  # 選單內容
        {
            "bounds": {"x": 0, "y": 0, "width": 830, "height": 280},
            "action": {"type": "postback", "data": "no-data"},  # 按鈕 A 使用 postback
        },
        {
            "bounds": {"x": 835, "y": 0, "width": 830, "height": 640},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "bbb",
                "data": "change-to-bbb",
            },  # 按鈕 B 使用 richmenuswitch
        },
        {
            "bounds": {"x": 1670, "y": 0, "width": 830, "height": 640},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "ccc",
                "data": "change-to-ccc",
            },  # 按鈕 C 使用 richmenuswitch
        },
    ],
}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

line_bot_api = LineBotApi("你的 Access Token")

# 開啟對應的圖片
with open("line-rich-menu-switch-demo-a.jpg", "rb") as f:
    line_bot_api.set_rich_menu_image("你的圖文選單 ID", "image/jpeg", f)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}
body = {"richMenuAliasId": "aaa", "richMenuId": "圖文選單 id"}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu/alias",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}
req = requests.request(
    "POST", "https://api.line.me/v2/bot/user/all/richmenu/圖文選單 id", headers=headers
)
print(req.text)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

body = {
    "size": {"width": 2500, "height": 1200},  # 設定尺寸
    "selected": "true",  # 預設是否顯示
    "name": "bbb",  # 選單名稱 ( 別名 Alias Id )
    "chatBarText": "選單 B",  # 選單在 LINE 顯示的標題
    "areas": [  # 選單內容
        {
            "bounds": {"x": 0, "y": 0, "width": 830, "height": 280},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "aaa",
                "data": "change-to-aaa",
            },  # 按鈕 A 使用 richmenuswitch
        },
        {
            "bounds": {"x": 835, "y": 0, "width": 830, "height": 640},
            "action": {"type": "postback", "data": "no-data"},  # 按鈕 B 使用 postback
        },
        {
            "bounds": {"x": 1670, "y": 0, "width": 830, "height": 640},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "ccc",
                "data": "change-to-ccc",
            },  # 按鈕 C 使用 richmenuswitch
        },
    ],
}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

line_bot_api = LineBotApi("你的 Access Token")

# 開啟對應的圖片
with open("line-rich-menu-switch-demo-b.jpg", "rb") as f:
    line_bot_api.set_rich_menu_image("你的圖文選單 ID", "image/jpeg", f)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}
body = {"richMenuAliasId": "bbb", "richMenuId": "圖文選單 id"}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu/alias",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

body = {
    "size": {"width": 2500, "height": 1200},  # 設定尺寸
    "selected": "true",  # 預設是否顯示
    "name": "ccc",  # 選單名稱 ( 別名 Alias Id )
    "chatBarText": "選單 C",  # 選單在 LINE 顯示的標題
    "areas": [  # 選單內容
        {
            "bounds": {"x": 0, "y": 0, "width": 830, "height": 280},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "aaa",
                "data": "change-to-aaa",
            },  # 按鈕 A 使用 richmenuswitch
        },
        {
            "bounds": {"x": 835, "y": 0, "width": 830, "height": 640},
            "action": {
                "type": "richmenuswitch",
                "richMenuAliasId": "bbb",
                "data": "change-to-ccc",
            },  # 按鈕 B 使用 richmenuswitch
        },
        {
            "bounds": {"x": 1670, "y": 0, "width": 830, "height": 640},
            "action": {"type": "postback", "data": "no-data"},  # 按鈕 C 使用 postback
        },
    ],
}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler

line_bot_api = LineBotApi("你的 Access Token")

# 開啟對應的圖片
with open("line-rich-menu-switch-demo-c.jpg", "rb") as f:
    line_bot_api.set_rich_menu_image("你的圖文選單 ID", "image/jpeg", f)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}
body = {"richMenuAliasId": "ccc", "richMenuId": "圖文選單 id"}
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu/alias",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
print(req.text)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

"""
一本精通 - LINE BOT 開發技巧
"""

from flask_ngrok import run_with_ngrok
from flask import Flask, request

# 載入 LINE Message API 相關函式庫
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi("你的 LINE Channel access token")
        handler = WebhookHandler("你的 LINE Channel secret")
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        # 轉換內容為 json 格式
        json_data = json.loads(body)
        print(json_data)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()

print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok

from flask import Flask, request

# 載入 LINE Message API 相關函式庫
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        # 轉換內容為 json 格式
        json_data = json.loads(body)
        # 取得回傳訊息的 Token ( reply message 使用 )
        reply_token = json_data["events"][0]["replyToken"]
        # 取得使用者 ID ( push message 使用 )
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        # 如果傳送的是 message
        if "message" in json_data["events"][0]:
            # 如果 message 的類型是文字 text
            if json_data["events"][0]["message"]["type"] == "text":
                # 取出文字
                text = json_data["events"][0]["message"]["text"]
                # 如果是雷達回波圖相關的文字
                if text == "雷達回波圖" or text == "雷達回波":
                    # 傳送雷達回波圖 ( 加上時間戳記 )
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                else:
                    # 如果是一般文字，直接回覆同樣的文字
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


print("------------------------------------------------------------")  # 60個

url = "你取得的地震資訊 JSON 網址"
data = requests.get(url)
data_json = data.json()
eq = data_json["records"]["earthquake"]  # 轉換成 json 格式
for i in eq:
    loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
    val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 芮氏規模
    dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
    eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
    print(f"地震發生於{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}")

print("------------------------------------------------------------")  # 60個

from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        json_data = json.loads(body)
        reply_token = json_data["events"][0]["replyToken"]
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        if "message" in json_data["events"][0]:
            if json_data["events"][0]["message"]["type"] == "text":
                text = json_data["events"][0]["message"]["text"]
                if text == "雷達回波圖" or text == "雷達回波":
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                # 如果是地震相關的文字
                elif text == "地震資訊" or text == "地震":
                    # 爬取地震資訊
                    msg = earth_quake()
                    # 傳送地震資訊 ( 用 push 方法，因為 reply 只能用一次 )
                    push_message(msg[0], user_id, access_token)
                    # 傳送地震圖片 ( 用 reply 方法 )
                    reply_image(msg[1], reply_token, access_token)
                else:
                    # 如果是一般文字，直接回覆同樣的文字
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# 地震資訊函式
def earth_quake():
    # 預設回傳的訊息
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        # 爬取地震資訊網址
        e_data = requests.get(url)
        # json 格式化訊息內容
        e_data_json = e_data.json()
        # 取出地震資訊
        eq = e_data_json["records"]["earthquake"]
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 地震規模
            dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
            eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
            img = i["reportImageURI"]  # 地震圖
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break  # 取出第一筆資料後就 break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


print("------------------------------------------------------------")  # 60個

# Colab 使用，本機環境請刪除
from flask_ngrok import run_with_ngrok

from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        json_data = json.loads(body)
        reply_token = json_data["events"][0]["replyToken"]
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        if "message" in json_data["events"][0]:
            # 如果 message 的類型是地圖 location
            if json_data["events"][0]["message"]["type"] == "location":
                # 取出地址資訊，並將「台」換成「臺」
                address = json_data["events"][0]["message"]["address"].replace("台", "臺")
                print(address)
            if json_data["events"][0]["message"]["type"] == "text":
                text = json_data["events"][0]["message"]["text"]
                if text == "雷達回波圖" or text == "雷達回波":
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                # 如果是地震相關的文字
                elif text == "地震資訊" or text == "地震":
                    # 爬取地震資訊
                    msg = earth_quake()
                    # 傳送地震資訊 ( 用 push 方法，因為 reply 只能用一次 )
                    push_message(msg[0], user_id, access_token)
                    # 傳送地震圖片 ( 用 reply 方法 )
                    reply_image(msg[1], reply_token, access_token)
                else:
                    # 如果是一般文字，直接回覆同樣的文字
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# 地震資訊函式
def earth_quake():
    # 預設回傳的訊息
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        # 爬取地震資訊網址
        e_data = requests.get(url)
        # json 格式化訊息內容
        e_data_json = e_data.json()
        # 取出地震資訊
        eq = e_data_json["records"]["earthquake"]
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 地震規模
            dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
            eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
            img = i["reportImageURI"]  # 地震圖
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break  # 取出第一筆資料後就 break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


print("------------------------------------------------------------")  # 60個

# Colab 使用，本機環境請刪除
from flask_ngrok import run_with_ngrok

from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

import statistics  # import statistics 函式庫

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        json_data = json.loads(body)
        reply_token = json_data["events"][0]["replyToken"]
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        if "message" in json_data["events"][0]:
            # 如果 message 的類型是地圖 location
            if json_data["events"][0]["message"]["type"] == "location":
                # 取出地址資訊，並將「台」換成「臺」
                address = json_data["events"][0]["message"]["address"].replace("台", "臺")
                print(address)
                # 回覆爬取到的相關氣象資訊
                reply_message(
                    f"{address}\n\n{current_weather(address)}",
                    reply_token,
                    access_token,
                )
            if json_data["events"][0]["message"]["type"] == "text":
                text = json_data["events"][0]["message"]["text"]
                if text == "雷達回波圖" or text == "雷達回波":
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                # 如果是地震相關的文字
                elif text == "地震資訊" or text == "地震":
                    # 爬取地震資訊
                    msg = earth_quake()
                    # 傳送地震資訊 ( 用 push 方法，因為 reply 只能用一次 )
                    push_message(msg[0], user_id, access_token)
                    # 傳送地震圖片 ( 用 reply 方法 )
                    reply_image(msg[1], reply_token, access_token)
                else:
                    # 如果是一般文字，直接回覆同樣的文字
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# 地震資訊函式
def earth_quake():
    # 預設回傳的訊息
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        # 爬取地震資訊網址
        e_data = requests.get(url)
        # json 格式化訊息內容
        e_data_json = e_data.json()
        # 取出地震資訊
        eq = e_data_json["records"]["earthquake"]
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 地震規模
            dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
            eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
            img = i["reportImageURI"]  # 地震圖
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break  # 取出第一筆資料後就 break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# 目前天氣函式
def current_weather(address):
    # 定義好待會要用的變數
    city_list, area_list, area_list2 = {}, {}, {}
    # 預設回傳訊息
    msg = "找不到氣象資訊。"

    # 定義取得資料的函式
    def get_data(url):
        # 爬取目前天氣網址的資料
        w_data = requests.get(url)
        # json 格式化訊息內容
        w_data_json = w_data.json()
        # 取出對應地點的內容
        location = w_data_json["cwbopendata"]["location"]
        for i in location:
            name = i["locationName"]  # 測站地點
            city = i["parameter"][0]["parameterValue"]  # 縣市名稱
            area = i["parameter"][2]["parameterValue"]  # 鄉鎮行政區
            temp = check_data(i["weatherElement"][3]["elementValue"]["value"])  # 氣溫
            humd = check_data(
                round(float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1)
            )  # 相對濕度
            r24 = check_data(i["weatherElement"][6]["elementValue"]["value"])  # 累積雨量
            if area not in area_list:
                # 以鄉鎮區域為 key，儲存需要的資訊
                area_list[area] = {"temp": temp, "humd": humd, "r24": r24}
            if city not in city_list:
                # 以主要縣市名稱為 key，準備紀錄裡面所有鄉鎮的數值
                city_list[city] = {"temp": [], "humd": [], "r24": []}
            city_list[city]["temp"].append(temp)  # 記錄主要縣市裡鄉鎮區域的溫度 ( 串列格式 )
            city_list[city]["humd"].append(humd)  # 記錄主要縣市裡鄉鎮區域的濕度 ( 串列格式 )
            city_list[city]["r24"].append(r24)  # 記錄主要縣市裡鄉鎮區域的雨量 ( 串列格式 )

    # 定義如果數值小於 0，回傳 False 的函式
    def check_data(e):
        return False if float(e) < 0 else float(e)

    # 定義產生回傳訊息的函式
    def msg_content(loc, msg):
        a = msg
        for i in loc:
            if i in address:  # 如果地址裡存在 key 的名稱
                temp = f"氣溫 {loc[i]['temp']} 度，" if loc[i]["temp"] != False else ""
                humd = f"相對濕度 {loc[i]['humd']}%，" if loc[i]["humd"] != False else ""
                r24 = f"累積雨量 {loc[i]['r24']}mm" if loc[i]["r24"] != False else ""
                description = f"{temp}{humd}{r24}".strip("，")
                a = f"{description}。"  # 取出 key 的內容作為回傳訊息使用
                break
        return a

    try:
        # 因為目前天氣有兩組網址，兩組都爬取
        code = "你的氣象資料授權碼"
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0001-001?Authorization={code}&downloadType=WEB&format=JSON"
        )
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0003-001?Authorization={code}&downloadType=WEB&format=JSON"
        )

        for i in city_list:
            if i not in area_list2:
                # 將主要縣市裡的數值平均後，以主要縣市名稱為 key，再度儲存一次，如果找不到鄉鎮區域，就使用平均數值
                area_list2[i] = {
                    "temp": round(statistics.mean(city_list[i]["temp"]), 1),
                    "humd": round(statistics.mean(city_list[i]["humd"]), 1),
                    "r24": round(statistics.mean(city_list[i]["r24"]), 1),
                }
        msg = msg_content(area_list2, msg)  # 將訊息改為「大縣市」
        msg = msg_content(area_list, msg)  # 將訊息改為「鄉鎮區域」
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


print("------------------------------------------------------------")  # 60個

# Colab 使用，本機環境請刪除
from flask_ngrok import run_with_ngrok

from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

import statistics  # import statistics 函式庫

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        json_data = json.loads(body)
        reply_token = json_data["events"][0]["replyToken"]
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        if "message" in json_data["events"][0]:
            # 如果 message 的類型是地圖 location
            if json_data["events"][0]["message"]["type"] == "location":
                # 取出地址資訊，並將「台」換成「臺」
                address = json_data["events"][0]["message"]["address"].replace("台", "臺")
                print(address)
                # 回覆爬取到的相關氣象資訊
                reply_message(
                    f"{address}\n\n{current_weather(address)}\n\n{forecast(address)}",
                    reply_token,
                    access_token,
                )
            if json_data["events"][0]["message"]["type"] == "text":
                text = json_data["events"][0]["message"]["text"]
                if text == "雷達回波圖" or text == "雷達回波":
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                # 如果是地震相關的文字
                elif text == "地震資訊" or text == "地震":
                    # 爬取地震資訊
                    msg = earth_quake()
                    # 傳送地震資訊 ( 用 push 方法，因為 reply 只能用一次 )
                    push_message(msg[0], user_id, access_token)
                    # 傳送地震圖片 ( 用 reply 方法 )
                    reply_image(msg[1], reply_token, access_token)
                else:
                    # 如果是一般文字，直接回覆同樣的文字
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# 地震資訊函式
def earth_quake():
    # 預設回傳的訊息
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        # 爬取地震資訊網址
        e_data = requests.get(url)
        # json 格式化訊息內容
        e_data_json = e_data.json()
        # 取出地震資訊
        eq = e_data_json["records"]["earthquake"]
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 地震規模
            dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
            eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
            img = i["reportImageURI"]  # 地震圖
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break  # 取出第一筆資料後就 break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# 目前天氣函式
def current_weather(address):
    # 定義好待會要用的變數
    city_list, area_list, area_list2 = {}, {}, {}
    # 預設回傳訊息
    msg = "找不到氣象資訊。"

    # 定義取得資料的函式
    def get_data(url):
        # 爬取目前天氣網址的資料
        w_data = requests.get(url)
        # json 格式化訊息內容
        w_data_json = w_data.json()
        # 取出對應地點的內容
        location = w_data_json["cwbopendata"]["location"]
        for i in location:
            name = i["locationName"]  # 測站地點
            city = i["parameter"][0]["parameterValue"]  # 縣市名稱
            area = i["parameter"][2]["parameterValue"]  # 鄉鎮行政區
            temp = check_data(i["weatherElement"][3]["elementValue"]["value"])  # 氣溫
            humd = check_data(
                round(float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1)
            )  # 相對濕度
            r24 = check_data(i["weatherElement"][6]["elementValue"]["value"])  # 累積雨量
            if area not in area_list:
                # 以鄉鎮區域為 key，儲存需要的資訊
                area_list[area] = {"temp": temp, "humd": humd, "r24": r24}
            if city not in city_list:
                # 以主要縣市名稱為 key，準備紀錄裡面所有鄉鎮的數值
                city_list[city] = {"temp": [], "humd": [], "r24": []}
            city_list[city]["temp"].append(temp)  # 記錄主要縣市裡鄉鎮區域的溫度 ( 串列格式 )
            city_list[city]["humd"].append(humd)  # 記錄主要縣市裡鄉鎮區域的濕度 ( 串列格式 )
            city_list[city]["r24"].append(r24)  # 記錄主要縣市裡鄉鎮區域的雨量 ( 串列格式 )

    # 定義如果數值小於 0，回傳 False 的函式
    def check_data(e):
        return False if float(e) < 0 else float(e)

    # 定義產生回傳訊息的函式
    def msg_content(loc, msg):
        a = msg
        for i in loc:
            if i in address:  # 如果地址裡存在 key 的名稱
                temp = f"氣溫 {loc[i]['temp']} 度，" if loc[i]["temp"] != False else ""
                humd = f"相對濕度 {loc[i]['humd']}%，" if loc[i]["humd"] != False else ""
                r24 = f"累積雨量 {loc[i]['r24']}mm" if loc[i]["r24"] != False else ""
                description = f"{temp}{humd}{r24}".strip("，")
                a = f"{description}。"  # 取出 key 的內容作為回傳訊息使用
                break
        return a

    try:
        # 因為目前天氣有兩組網址，兩組都爬取
        code = "你的氣象資料授權碼"
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0001-001?Authorization={code}&downloadType=WEB&format=JSON"
        )
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0003-001?Authorization={code}&downloadType=WEB&format=JSON"
        )

        for i in city_list:
            if i not in area_list2:
                # 將主要縣市裡的數值平均後，以主要縣市名稱為 key，再度儲存一次，如果找不到鄉鎮區域，就使用平均數值
                area_list2[i] = {
                    "temp": round(statistics.mean(city_list[i]["temp"]), 1),
                    "humd": round(statistics.mean(city_list[i]["humd"]), 1),
                    "r24": round(statistics.mean(city_list[i]["r24"]), 1),
                }
        msg = msg_content(area_list2, msg)  # 將訊息改為「大縣市」
        msg = msg_content(area_list, msg)  # 將訊息改為「鄉鎮區域」
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# 氣象預報函式
def forecast(address):
    area_list = {}
    # 將主要縣市個別的 JSON 代碼列出
    json_api = {
        "宜蘭縣": "F-D0047-001",
        "桃園市": "F-D0047-005",
        "新竹縣": "F-D0047-009",
        "苗栗縣": "F-D0047-013",
        "彰化縣": "F-D0047-017",
        "南投縣": "F-D0047-021",
        "雲林縣": "F-D0047-025",
        "嘉義縣": "F-D0047-029",
        "屏東縣": "F-D0047-033",
        "臺東縣": "F-D0047-037",
        "花蓮縣": "F-D0047-041",
        "澎湖縣": "F-D0047-045",
        "基隆市": "F-D0047-049",
        "新竹市": "F-D0047-053",
        "嘉義市": "F-D0047-057",
        "臺北市": "F-D0047-061",
        "高雄市": "F-D0047-065",
        "新北市": "F-D0047-069",
        "臺中市": "F-D0047-073",
        "臺南市": "F-D0047-077",
        "連江縣": "F-D0047-081",
        "金門縣": "F-D0047-085",
    }
    msg = "找不到天氣預報資訊。"  # 預設回傳訊息
    try:
        code = "你的氣象開放平台授權碼"
        url = f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-C0032-001?Authorization={code}&downloadType=WEB&format=JSON"
        f_data = requests.get(url)  # 取得主要縣市預報資料
        f_data_json = f_data.json()  # json 格式化訊息內容
        # 取得縣市的預報內容
        location = f_data_json["cwbopendata"]["dataset"]["location"]
        for i in location:
            city = i["locationName"]  # 縣市名稱
            wx8 = i["weatherElement"][0]["time"][0]["parameter"][
                "parameterName"
            ]  # 天氣現象
            mint8 = i["weatherElement"][1]["time"][0]["parameter"][
                "parameterName"
            ]  # 最低溫
            maxt8 = i["weatherElement"][2]["time"][0]["parameter"][
                "parameterName"
            ]  # 最高溫
            ci8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]  # 舒適度
            pop8 = i["weatherElement"][2]["time"][0]["parameter"][
                "parameterName"
            ]  # 降雨機率
            # 組合成回傳的訊息，存在以縣市名稱為 key 的字典檔裡
            area_list[city] = f"未來 8 小時{wx8}，最高溫 {maxt8} 度，最低溫 {mint8} 度，降雨機率 {pop8} %"
        for i in area_list:
            if i in address:  # 如果使用者的地址包含縣市名稱
                msg = area_list[i]  # 將 msg 換成對應的預報資訊
                # 將進一步的預報網址換成對應的預報網址
                url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/{json_api[i]}?Authorization={code}&elementName=WeatherDescription"
                f_data = requests.get(url)  # 取得主要縣市裡各個區域鄉鎮的氣象預報
                f_data_json = f_data.json()  # json 格式化訊息內容
                # 取得預報內容
                location = f_data_json["records"]["locations"][0]["location"]
                break
        for i in location:
            city = i["locationName"]  # 取得縣市名稱
            wd = i["weatherElement"][0]["time"][1]["elementValue"][0]["value"]  # 綜合描述
            if city in address:  # 如果使用者的地址包含鄉鎮區域名稱
                msg = f"未來八小時天氣{wd}"  # 將 msg 換成對應的預報資訊
                break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


print("------------------------------------------------------------")  # 60個


# Colab 使用，本機環境請刪除
from flask_ngrok import run_with_ngrok

from flask import Flask, request
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage

import statistics

app = Flask(__name__)

access_token = "你的 LINE Channel access token"
channel_secret = "你的 LINE Channel secret"


@app.route("/", methods=["POST"])
def linebot():
    body = request.get_data(as_text=True)
    try:
        line_bot_api = LineBotApi(access_token)
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]
        handler.handle(body, signature)
        json_data = json.loads(body)
        reply_token = json_data["events"][0]["replyToken"]
        user_id = json_data["events"][0]["source"]["userId"]
        print(json_data)
        if "message" in json_data["events"][0]:
            if json_data["events"][0]["message"]["type"] == "location":
                address = json_data["events"][0]["message"]["address"].replace("台", "臺")
                print(address)
                # 回覆爬取到的相關氣象資訊
                reply_message(
                    f"{address}\n\n{current_weather(address)}\n\n{aqi(address)}\n\n{forecast(address)}",
                    reply_token,
                    access_token,
                )
            if json_data["events"][0]["message"]["type"] == "text":
                text = json_data["events"][0]["message"]["text"]
                if text == "雷達回波圖" or text == "雷達回波":
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                elif text == "地震資訊" or text == "地震":
                    msg = earth_quake()
                    push_message(msg[0], user_id, access_token)
                    reply_image(msg[1], reply_token, access_token)
                else:
                    reply_message(text, reply_token, access_token)
    except:
        print("error")
    return "OK"


if __name__ == "__main__":
    # Colab 使用，本機環境請刪除
    run_with_ngrok(app)
    app.run()


# 地震資訊函式
def earth_quake():
    # 預設回傳的訊息
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        e_data = requests.get(url)
        e_data_json = e_data.json()
        eq = e_data_json["records"]["earthquake"]
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]
            dep = i["earthquakeInfo"]["depth"]["value"]
            eq_time = i["earthquakeInfo"]["originTime"]
            img = i["reportImageURI"]
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break
        return msg
    except:
        return msg


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# 目前天氣函式
def current_weather(address):
    city_list, area_list, area_list2 = {}, {}, {}
    msg = "找不到氣象資訊。"

    def get_data(url):
        w_data = requests.get(url)
        w_data_json = w_data.json()
        location = w_data_json["cwbopendata"]["location"]
        for i in location:
            name = i["locationName"]
            city = i["parameter"][0]["parameterValue"]
            area = i["parameter"][2]["parameterValue"]
            temp = check_data(i["weatherElement"][3]["elementValue"]["value"])
            humd = check_data(
                round(float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1)
            )
            r24 = check_data(i["weatherElement"][6]["elementValue"]["value"])
            if area not in area_list:
                area_list[area] = {"temp": temp, "humd": humd, "r24": r24}
            if city not in city_list:
                city_list[city] = {"temp": [], "humd": [], "r24": []}
            city_list[city]["temp"].append(temp)
            city_list[city]["humd"].append(humd)
            city_list[city]["r24"].append(r24)

    def check_data(e):
        return False if float(e) < 0 else float(e)

    def msg_content(loc, msg):
        a = msg
        for i in loc:
            if i in address:
                temp = f"氣溫 {loc[i]['temp']} 度，" if loc[i]["temp"] != False else ""
                humd = f"相對濕度 {loc[i]['humd']}%，" if loc[i]["humd"] != False else ""
                r24 = f"累積雨量 {loc[i]['r24']}mm" if loc[i]["r24"] != False else ""
                description = f"{temp}{humd}{r24}".strip("，")
                a = f"{description}。"
                break
        return a

    try:
        code = "你的氣象資料授權碼"
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0001-001?Authorization={code}&downloadType=WEB&format=JSON"
        )
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0003-001?Authorization={code}&downloadType=WEB&format=JSON"
        )

        for i in city_list:
            if i not in area_list2:
                area_list2[i] = {
                    "temp": round(statistics.mean(city_list[i]["temp"]), 1),
                    "humd": round(statistics.mean(city_list[i]["humd"]), 1),
                    "r24": round(statistics.mean(city_list[i]["r24"]), 1),
                }
        msg = msg_content(area_list2, msg)
        msg = msg_content(area_list, msg)
        return msg
    except:
        return msg


def forecast(address):
    area_list = {}
    json_api = {
        "宜蘭縣": "F-D0047-001",
        "桃園市": "F-D0047-005",
        "新竹縣": "F-D0047-009",
        "苗栗縣": "F-D0047-013",
        "彰化縣": "F-D0047-017",
        "南投縣": "F-D0047-021",
        "雲林縣": "F-D0047-025",
        "嘉義縣": "F-D0047-029",
        "屏東縣": "F-D0047-033",
        "臺東縣": "F-D0047-037",
        "花蓮縣": "F-D0047-041",
        "澎湖縣": "F-D0047-045",
        "基隆市": "F-D0047-049",
        "新竹市": "F-D0047-053",
        "嘉義市": "F-D0047-057",
        "臺北市": "F-D0047-061",
        "高雄市": "F-D0047-065",
        "新北市": "F-D0047-069",
        "臺中市": "F-D0047-073",
        "臺南市": "F-D0047-077",
        "連江縣": "F-D0047-081",
        "金門縣": "F-D0047-085",
    }
    msg = "找不到天氣預報資訊。"
    try:
        code = "你的氣象開放平台授權碼"
        url = f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-C0032-001?Authorization={code}&downloadType=WEB&format=JSON"
        f_data = requests.get(url)
        f_data_json = f_data.json()
        location = f_data_json["cwbopendata"]["dataset"]["location"]
        for i in location:
            city = i["locationName"]
            wx8 = i["weatherElement"][0]["time"][0]["parameter"]["parameterName"]
            mint8 = i["weatherElement"][1]["time"][0]["parameter"]["parameterName"]
            maxt8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]
            ci8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]
            pop8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]
            area_list[city] = f"未來 8 小時{wx8}，最高溫 {maxt8} 度，最低溫 {mint8} 度，降雨機率 {pop8} %"
        for i in area_list:
            if i in address:
                msg = area_list[i]
                url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/{json_api[i]}?Authorization={code}&elementName=WeatherDescription"
                f_data = requests.get(url)
                f_data_json = f_data.json()
                location = f_data_json["records"]["locations"][0]["location"]
                break
        for i in location:
            city = i["locationName"]
            wd = i["weatherElement"][0]["time"][1]["elementValue"][0]["value"]
            if city in address:
                msg = f"未來八小時天氣{wd}"
                break
        return msg
    except:
        return msg


# 空氣品質函式
def aqi(address):
    city_list, site_list = {}, {}
    msg = "找不到空氣品質資訊。"
    try:
        # 2022/12 時氣象局有修改了 API 內容，將部份大小寫混合全改成小寫，因此程式碼也跟著修正
        url = "https://data.epa.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"
        a_data = requests.get(url)  # 使用 get 方法透過空氣品質指標 API 取得內容
        a_data_json = a_data.json()  # json 格式化訊息內容
        for i in a_data_json["records"]:  # 依序取出 records 內容的每個項目
            city = i["county"]  # 取出縣市名稱
            if city not in city_list:
                city_list[city] = []  # 以縣市名稱為 key，準備存入串列資料
            site = i["sitename"]  # 取出鄉鎮區域名稱
            aqi = int(i["aqi"])  # 取得 AQI 數值
            status = i["status"]  # 取得空氣品質狀態
            site_list[site] = {"aqi": aqi, "status": status}  # 記錄鄉鎮區域空氣品質
            city_list[city].append(aqi)  # 將各個縣市裡的鄉鎮區域空氣 aqi 數值，以串列方式放入縣市名稱的變數裡
        for i in city_list:
            if i in address:  # 如果地址裡包含縣市名稱的 key，就直接使用對應的內容
                # 參考 https://airtw.epa.gov.tw/cht/Information/Standard/AirQualityIndicator.aspx
                aqi_val = round(
                    statistics.mean(city_list[i]), 0
                )  # 計算平均數值，如果找不到鄉鎮區域，就使用縣市的平均值
                aqi_status = ""  # 手動判斷對應的空氣品質說明文字
                if aqi_val <= 50:
                    aqi_status = "良好"
                elif aqi_val > 50 and aqi_val <= 100:
                    aqi_status = "普通"
                elif aqi_val > 100 and aqi_val <= 150:
                    aqi_status = "對敏感族群不健康"
                elif aqi_val > 150 and aqi_val <= 200:
                    aqi_status = "對所有族群不健康"
                elif aqi_val > 200 and aqi_val <= 300:
                    aqi_status = "非常不健康"
                else:
                    aqi_status = "危害"
                msg = f"空氣品質{aqi_status} ( AQI {aqi_val} )。"  # 定義回傳的訊息
                break
        for i in site_list:
            if i in address:  # 如果地址裡包含鄉鎮區域名稱的 key，就直接使用對應的內容
                msg = f'空氣品質{site_list[i]["status"]} ( AQI {site_list[i]["aqi"]} )。'
                break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

body = {
    "size": {"width": 2500, "height": 640},  # 設定尺寸
    "selected": "true",  # 預設是否顯示
    "name": "bbb",  # 選單名稱
    "chatBarText": "b",  # 選單在 LINE 顯示的標題
    "areas": [  # 選單內容
        {
            "bounds": {"x": 0, "y": 0, "width": 1250, "height": 640},  # 選單位置與大小
            "action": {
                "type": "uri",
                "uri": "https://line.me/R/nv/location/",
            },  # 點擊後開啟地圖定位，傳送位置資訊
        },
        {
            "bounds": {"x": 1251, "y": 0, "width": 625, "height": 640},  # 選單位置與大小
            "action": {"type": "message", "text": "雷達回波圖"},  # 點擊後傳送文字
        },
        {
            "bounds": {"x": 1879, "y": 0, "width": 625, "height": 640},  # 選單位置與大小
            "action": {"type": "message", "text": "地震資訊"},  # 點擊後傳送文字
        },
    ],
}
# 向指定網址發送 request
req = requests.request(
    "POST",
    "https://api.line.me/v2/bot/richmenu",
    headers=headers,
    data=json.dumps(body).encode("utf-8"),
)
# 印出得到的結果
print(req.text)

print("------------------------------------------------------------")  # 60個


from linebot import LineBotApi, WebhookHandler

line_bot_api = LineBotApi("你的 access token")

# 開啟對應的圖片
with open("line-bot-weather-demo.jpg", "rb") as f:
    line_bot_api.set_rich_menu_image("你的圖文選單 ID", "image/jpeg", f)

print("------------------------------------------------------------")  # 60個

headers = {
    "Authorization": "Bearer 你的 access token",
    "Content-Type": "application/json",
}

req = requests.request(
    "POST", "https://api.line.me/v2/bot/user/all/richmenu/圖文選單 id", headers=headers
)

print(req.text)

print("------------------------------------------------------------")  # 60個

from linebot import LineBotApi, WebhookHandler
from linebot.models import (
    TextSendMessage,
    StickerSendMessage,
    ImageSendMessage,
    LocationSendMessage,
)
import statistics

access_token = "你的 access token"
channel_secret = "你的 channel_secret"


def linebot(request):
    body = request.get_data(as_text=True)
    try:
        json_data = json.loads(body)  # json 格式化訊息內容
        line_bot_api = LineBotApi(access_token)  # 確認 token 是否正確
        handler = WebhookHandler(channel_secret)
        signature = request.headers["X-Line-Signature"]  # 加入回傳的 headers
        handler.handle(body, signature)  # 綁定訊息回傳的相關資訊
        reply_token = json_data["events"][0][
            "replyToken"
        ]  # 取得回傳訊息的 Token ( reply message 使用 )
        user_id = json_data["events"][0]["source"][
            "userId"
        ]  # 取得使用者 ID ( push message 使用 )
        print(json_data)
        if "message" in json_data["events"][0]:  # 如果傳送的是 message
            if (
                json_data["events"][0]["message"]["type"] == "location"
            ):  # 如果 message 的類型是地圖 location
                address = json_data["events"][0]["message"]["address"].replace(
                    "台", "臺"
                )  # 取出地址資訊，並將「台」換成「臺」
                reply_message(
                    f"{address}\n\n{aqi(address)}\n\n{current_weather(address)}\n\n{forecast(address)}",
                    reply_token,
                    access_token,
                )  # 回覆爬取到的相關氣象資訊
            if (
                json_data["events"][0]["message"]["type"] == "text"
            ):  # 如果 message 的類型是文字 text
                text = json_data["events"][0]["message"]["text"]  # 取出文字
                if text == "地震資訊" or text == "地震":  # 如果是地震相關的文字
                    msg = earth_quake()  # 爬取地震資訊
                    push_message(
                        msg[0], user_id, access_token
                    )  # 傳送地震資訊 ( 用 push 方法，因為 reply 只能用一次 )
                    reply_image(
                        msg[1], reply_token, access_token
                    )  # 傳送地震圖片 ( 用 reply 方法 )
                elif text == "雷達回波圖" or text == "雷達回波":  # 如果是雷達回波圖相關的文字
                    # 傳送雷達回波圖 ( 加上時間戳記 )
                    reply_image(
                        f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-001.png?{time.time_ns()}",
                        reply_token,
                        access_token,
                    )
                else:
                    reply_message(text, reply_token, access_token)  # 如果是一般文字，直接回覆同樣的文字
    except:
        print("error")
    return "OK"


# 氣象預報函式
def forecast(address):
    area_list = {}
    # 將主要縣市個別的 JSON 代碼列出
    json_api = {
        "宜蘭縣": "F-D0047-001",
        "桃園市": "F-D0047-005",
        "新竹縣": "F-D0047-009",
        "苗栗縣": "F-D0047-013",
        "彰化縣": "F-D0047-017",
        "南投縣": "F-D0047-021",
        "雲林縣": "F-D0047-025",
        "嘉義縣": "F-D0047-029",
        "屏東縣": "F-D0047-033",
        "臺東縣": "F-D0047-037",
        "花蓮縣": "F-D0047-041",
        "澎湖縣": "F-D0047-045",
        "基隆市": "F-D0047-049",
        "新竹市": "F-D0047-053",
        "嘉義市": "F-D0047-057",
        "臺北市": "F-D0047-061",
        "高雄市": "F-D0047-065",
        "新北市": "F-D0047-069",
        "臺中市": "F-D0047-073",
        "臺南市": "F-D0047-077",
        "連江縣": "F-D0047-081",
        "金門縣": "F-D0047-085",
    }
    msg = "找不到天氣預報資訊。"  # 預設回傳訊息
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/F-C0032-001?Authorization={code}&downloadType=WEB&format=JSON"
        f_data = requests.get(url)  # 取得主要縣市預報資料
        f_data_json = f_data.json()  # json 格式化訊息內容
        location = f_data_json["cwbopendata"]["dataset"]["location"]  # 取得縣市的預報內容
        for i in location:
            city = i["locationName"]  # 縣市名稱
            wx8 = i["weatherElement"][0]["time"][0]["parameter"][
                "parameterName"
            ]  # 天氣現象
            mint8 = i["weatherElement"][1]["time"][0]["parameter"][
                "parameterName"
            ]  # 最低溫
            maxt8 = i["weatherElement"][2]["time"][0]["parameter"][
                "parameterName"
            ]  # 最高溫
            ci8 = i["weatherElement"][2]["time"][0]["parameter"]["parameterName"]  # 舒適度
            pop8 = i["weatherElement"][2]["time"][0]["parameter"][
                "parameterName"
            ]  # 降雨機率
            area_list[
                city
            ] = f"未來 8 小時{wx8}，最高溫 {maxt8} 度，最低溫 {mint8} 度，降雨機率 {pop8} %"  # 組合成回傳的訊息，存在以縣市名稱為 key 的字典檔裡
        for i in area_list:
            if i in address:  # 如果使用者的地址包含縣市名稱
                msg = area_list[i]  # 將 msg 換成對應的預報資訊
                # 將進一步的預報網址換成對應的預報網址
                url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/{json_api[i]}?Authorization={code}&elementName=WeatherDescription"
                f_data = requests.get(url)  # 取得主要縣市裡各個區域鄉鎮的氣象預報
                f_data_json = f_data.json()  # json 格式化訊息內容
                location = f_data_json["records"]["locations"][0]["location"]  # 取得預報內容
                break
        for i in location:
            city = i["locationName"]  # 取得縣市名稱
            wd = i["weatherElement"][0]["time"][1]["elementValue"][0]["value"]  # 綜合描述
            if city in address:  # 如果使用者的地址包含鄉鎮區域名稱
                msg = f"未來八小時天氣{wd}"  # 將 msg 換成對應的預報資訊
                break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# 目前天氣函式
def current_weather(address):
    city_list, area_list, area_list2 = {}, {}, {}  # 定義好待會要用的變數
    msg = "找不到氣象資訊。"  # 預設回傳訊息

    # 定義取得資料的函式
    def get_data(url):
        w_data = requests.get(url)  # 爬取目前天氣網址的資料
        w_data_json = w_data.json()  # json 格式化訊息內容
        location = w_data_json["cwbopendata"]["location"]  # 取出對應地點的內容
        for i in location:
            name = i["locationName"]  # 測站地點
            city = i["parameter"][0]["parameterValue"]  # 城市
            area = i["parameter"][2]["parameterValue"]  # 行政區
            temp = check_data(i["weatherElement"][3]["elementValue"]["value"])  # 氣溫
            humd = check_data(
                round(float(i["weatherElement"][4]["elementValue"]["value"]) * 100, 1)
            )  # 相對濕度
            r24 = check_data(i["weatherElement"][6]["elementValue"]["value"])  # 累積雨量
            if area not in area_list:
                area_list[area] = {
                    "temp": temp,
                    "humd": humd,
                    "r24": r24,
                }  # 以鄉鎮區域為 key，儲存需要的資訊
            if city not in city_list:
                city_list[city] = {
                    "temp": [],
                    "humd": [],
                    "r24": [],
                }  # 以主要縣市名稱為 key，準備紀錄裡面所有鄉鎮的數值
            city_list[city]["temp"].append(temp)  # 記錄主要縣市裡鄉鎮區域的溫度 ( 串列格式 )
            city_list[city]["humd"].append(humd)  # 記錄主要縣市裡鄉鎮區域的濕度 ( 串列格式 )
            city_list[city]["r24"].append(r24)  # 記錄主要縣市裡鄉鎮區域的雨量 ( 串列格式 )

    # 定義如果數值小於 0，回傳 False 的函式
    def check_data(e):
        return False if float(e) < 0 else float(e)

    # 定義產生回傳訊息的函式
    def msg_content(loc, msg):
        a = msg
        for i in loc:
            if i in address:  # 如果地址裡存在 key 的名稱
                temp = f"氣溫 {loc[i]['temp']} 度，" if loc[i]["temp"] != False else ""
                humd = f"相對濕度 {loc[i]['humd']}%，" if loc[i]["humd"] != False else ""
                r24 = f"累積雨量 {loc[i]['r24']}mm" if loc[i]["r24"] != False else ""
                description = f"{temp}{humd}{r24}".strip("，")
                a = f"{description}。"  # 取出 key 的內容作為回傳訊息使用
                break
        return a

    try:
        # 因為目前天氣有兩組網址，兩組都爬取
        code = "你的氣象資料授權碼"
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0001-001?Authorization={code}&downloadType=WEB&format=JSON"
        )
        get_data(
            f"https://opendata.cwa.gov.tw/fileapi/v1/opendataapi/O-A0003-001?Authorization={code}&downloadType=WEB&format=JSON"
        )

        for i in city_list:
            if (
                i not in area_list2
            ):  # 將主要縣市裡的數值平均後，以主要縣市名稱為 key，再度儲存一次，如果找不到鄉鎮區域，就使用平均數值
                area_list2[i] = {
                    "temp": round(statistics.mean(city_list[i]["temp"]), 1),
                    "humd": round(statistics.mean(city_list[i]["humd"]), 1),
                    "r24": round(statistics.mean(city_list[i]["r24"]), 1),
                }
        msg = msg_content(area_list2, msg)  # 將訊息改為「大縣市」
        msg = msg_content(area_list, msg)  # 將訊息改為「鄉鎮區域」
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# 空氣品質函式
def aqi(address):
    city_list, site_list = {}, {}
    msg = "找不到空氣品質資訊。"
    try:
        # 2022/12 時氣象局有修改了 API 內容，將部份大小寫混合全改成小寫，因此程式碼也跟著修正
        url = "https://data.epa.gov.tw/api/v2/aqx_p_432?api_key=e8dd42e6-9b8b-43f8-991e-b3dee723a52d&limit=1000&sort=ImportDate%20desc&format=JSON"
        a_data = requests.get(url)  # 使用 get 方法透過空氣品質指標 API 取得內容
        a_data_json = a_data.json()  # json 格式化訊息內容
        for i in a_data_json["records"]:  # 依序取出 records 內容的每個項目
            city = i["county"]  # 取出縣市名稱
            if city not in city_list:
                city_list[city] = []  # 以縣市名稱為 key，準備存入串列資料
            site = i["sitename"]  # 取出鄉鎮區域名稱
            aqi = int(i["aqi"])  # 取得 AQI 數值
            status = i["status"]  # 取得空氣品質狀態
            site_list[site] = {"aqi": aqi, "status": status}  # 記錄鄉鎮區域空氣品質
            city_list[city].append(aqi)  # 將各個縣市裡的鄉鎮區域空氣 aqi 數值，以串列方式放入縣市名稱的變數裡
        for i in city_list:
            if i in address:  # 如果地址裡包含縣市名稱的 key，就直接使用對應的內容
                # https://airtw.epa.gov.tw/cht/Information/Standard/AirQualityIndicator.aspx
                aqi_val = round(
                    statistics.mean(city_list[i]), 0
                )  # 計算平均數值，如果找不到鄉鎮區域，就使用縣市的平均值
                aqi_status = ""  # 手動判斷對應的空氣品質說明文字
                if aqi_val <= 50:
                    aqi_status = "良好"
                elif aqi_val > 50 and aqi_val <= 100:
                    aqi_status = "普通"
                elif aqi_val > 100 and aqi_val <= 150:
                    aqi_status = "對敏感族群不健康"
                elif aqi_val > 150 and aqi_val <= 200:
                    aqi_status = "對所有族群不健康"
                elif aqi_val > 200 and aqi_val <= 300:
                    aqi_status = "非常不健康"
                else:
                    aqi_status = "危害"
                msg = f"空氣品質{aqi_status} ( AQI {aqi_val} )。"  # 定義回傳的訊息
                break
        for i in site_list:
            if i in address:  # 如果地址裡包含鄉鎮區域名稱的 key，就直接使用對應的內容
                msg = f'空氣品質{site_list[i]["status"]} ( AQI {site_list[i]["aqi"]} )。'
                break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# 地震資訊函式
def earth_quake():
    msg = ["找不到地震資訊", "https://example.com/demo.jpg"]
    try:
        code = "你的氣象資料授權碼"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/E-A0016-001?Authorization={code}"
        e_data = requests.get(url)  # 爬取地震資訊網址
        e_data_json = e_data.json()  # json 格式化訊息內容
        eq = e_data_json["records"]["earthquake"]  # 取出地震資訊
        for i in eq:
            loc = i["earthquakeInfo"]["epiCenter"]["location"]  # 地震地點
            val = i["earthquakeInfo"]["magnitude"]["magnitudeValue"]  # 地震規模
            dep = i["earthquakeInfo"]["depth"]["value"]  # 地震深度
            eq_time = i["earthquakeInfo"]["originTime"]  # 地震時間
            img = i["reportImageURI"]  # 地震圖
            msg = [f"{loc}，芮氏規模 {val} 級，深度 {dep} 公里，發生時間 {eq_time}。", img]
            break  # 取出第一筆資料後就 break
        return msg  # 回傳 msg
    except:
        return msg  # 如果取資料有發生錯誤，直接回傳 msg


# LINE 回傳訊息函式
def reply_message(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"replyToken": rk, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE 回傳圖片函式
def reply_image(msg, rk, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "replyToken": rk,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/reply",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE push 訊息函式
def push_message(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {"to": uid, "messages": [{"type": "text", "text": msg}]}
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


# LINE push 圖片函式
def push_image(msg, uid, token):
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}
    body = {
        "to": uid,
        "messages": [
            {"type": "image", "originalContentUrl": msg, "previewImageUrl": msg}
        ],
    }
    req = requests.request(
        "POST",
        "https://api.line.me/v2/bot/message/push",
        headers=headers,
        data=json.dumps(body).encode("utf-8"),
    )
    print(req.text)


print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個

print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個

from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>hello world</h1>"


@app.route("/webhook", methods=["POST"])
def webhook():
    # 轉換成 dict 格式
    req = request.get_json()
    print(req)
    # 取得回覆文字
    reText = req["queryResult"]["fulfillmentText"]
    print(reText)
    # 在回覆的文字後方加上 ( webhook ) 識別
    return {"fulfillmentText": f"{reText} ( webhook )", "source": "webhookdata"}


app.run()

print("------------------------------------------------------------")  # 60個

from flask import Flask, request
from flask_ngrok import run_with_ngrok

app = Flask(__name__)
run_with_ngrok(app)  # 連結 ngrok


@app.route("/")
def home():
    return "<h1>hello world</h1>"


@app.route("/webhook", methods=["POST"])
def webhook():
    # 轉換成 dict 格式
    req = request.get_json()
    print(req)
    # 取得回覆文字
    reText = req["queryResult"]["fulfillmentText"]
    print(reText)
    # 在回覆的文字後方加上 ( webhook ) 識別
    return {"fulfillmentText": f"{reText} ( webhook )", "source": "webhookdata"}


app.run()

print("------------------------------------------------------------")  # 60個


def webhook(request):
    try:
        req = request.get_json()
        reText = req["queryResult"]["fulfillmentText"]
        return {"fulfillmentText": f"{reText} ( webhook )", "source": "webhookdata"}
    except:
        print(request.args)


print("------------------------------------------------------------")  # 60個

import google.cloud.dialogflow_v2 as dialogflow
from flask import Flask, request

# 讀取下載的金鑰 json
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dialogflow_key.json"
project_id = "XXXX"  # dialogflow 的 project id
language = "zh-TW"  # 語系
session_id = "oxxostudio"  # 自訂義的 session id


# 建立連接 Dialogflow 的函式
def dialogflowFn(text):
    # 使用 Token 和 dialogflow 建立連線
    session_client = dialogflow.SessionsClient()
    # 連接對應專案
    session = session_client.session_path(project_id, session_id)
    # 設定語系
    text_input = dialogflow.types.TextInput(text=text, language_code=language)
    # 根據語系取得輸入內容
    query_input = dialogflow.types.QueryInput(text=text_input)
    try:
        # 連線 Dialogflow 取得回應資料
        response = session_client.detect_intent(
            session=session, query_input=query_input
        )
        # 印出相關資訊
        print("input:", response.query_result.query_text)
        print("intent:", response.query_result.intent.display_name)
        print("reply:", response.query_result.fulfillment_text)
        # 回傳回應的文字
        return response.query_result.fulfillment_text
    except:
        return "error"


app = Flask(__name__)


@app.route("/")
def home():
    # 取得輸入的文字
    text = request.args.get("text")
    # 透過 Dialogflow 得到回應的文字
    reply = dialogflowFn(text)
    return reply


app.run()

print("------------------------------------------------------------")  # 60個

import google.cloud.dialogflow_v2 as dialogflow

# 金鑰 json
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dialogflow_key.json"
project_id = "XXXX"  # dialogflow 的 project id
language = "zh-TW"  # 語系
session_id = "oxxostudio"  # 自訂義的 session id


def dialogflowFn(text):
    # 使用 Token 和 dialogflow 建立連線
    session_client = dialogflow.SessionsClient()
    # 連接對應專案
    session = session_client.session_path(project_id, session_id)
    # 設定語系
    text_input = dialogflow.types.TextInput(text=text, language_code=language)
    # 根據語系取得輸入內容
    query_input = dialogflow.types.QueryInput(text=text_input)
    try:
        # 連線 Dialogflow 取得回應資料
        response = session_client.detect_intent(
            session=session, query_input=query_input
        )
        print("input:", response.query_result.query_text)
        print("intent:", response.query_result.intent.display_name)
        print("reply:", response.query_result.fulfillment_text)
        # 回傳回應的文字
        return response.query_result.fulfillment_text
    except:
        return "error"


def webhook(request):
    try:
        text = request.args.get("text")
        return dialogflowFn(text)
    except:
        print(request.args)


print("------------------------------------------------------------")  # 60個

from flask_ngrok import run_with_ngrok

from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>hello world</h1>"


@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json()  # 轉換成 dict 格式
    print(req)
    reText = req["queryResult"]["fulfillmentText"]  # 取得回覆文字
    print(reText)
    return {"fulfillmentText": f"{reText} ( webhook )", "source": "webhookdata"}


run_with_ngrok(app)

app.run()

print("------------------------------------------------------------")  # 60個

from flask import Flask, request

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>hello world</h1>"


@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json()
    print(req)
    # 取得 Dialogflow 的回應文字
    reText = req["queryResult"]["fulfillmentText"]
    # 取得 intent 分類
    intent = req["queryResult"]["intent"]["displayName"]
    # 取得 LINE replyToken
    replytoken = req["originalDetectIntentRequest"]["payload"]["data"]["replyToken"]
    token = "你的 LINE BOT Access Token"
    # 雷達回波圖網址，後方加上時間戳記，避免緩存
    img = f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}"
    # 如果收到的 intent 是 radar
    if intent == "radar":
        headers = {
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        }
        body = {
            "replyToken": replytoken,
            "messages": [
                {"type": "image", "originalContentUrl": img, "previewImageUrl": img}
            ],
        }
        # 使用 requests 方法回傳訊息到 ＬINE
        result = requests.request(
            "POST",
            "https://api.line.me/v2/bot/message/reply",
            headers=headers,
            data=json.dumps(body).encode("utf-8"),
        )
        print(result.text)
        # 完成後回傳訊息到 Dialogflow
        return {"source": "webhookdata"}
    # 如果收到的 intent 不是 radar
    else:
        # 使用 Dialogflow 產生的回應訊息
        return {"fulfillmentText": f"{reText} ( webhook )"}


app.run()

print("------------------------------------------------------------")  # 60個

from flask import Flask, request
from flask_ngrok import run_with_ngrok

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>hello world</h1>"


@app.route("/webhook", methods=["POST"])
def webhook():
    req = request.get_json()
    print(req)
    # 取得 Dialogflow 的回應文字
    reText = req["queryResult"]["fulfillmentText"]
    # 取得 intent 分類
    intent = req["queryResult"]["intent"]["displayName"]
    # 取得 LINE replyToken
    replytoken = req["originalDetectIntentRequest"]["payload"]["data"]["replyToken"]
    token = "你的 Access Token"
    # 雷達回波圖網址，後方加上時間戳記，避免緩存
    img = f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}"
    # 如果收到的 intent 是 radar
    if intent == "radar":
        headers = {
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
        }
        body = {
            "replyToken": replytoken,
            "messages": [
                {"type": "image", "originalContentUrl": img, "previewImageUrl": img}
            ],
        }
        # 使用 requests 方法回傳訊息到 ＬINE
        result = requests.request(
            "POST",
            "https://api.line.me/v2/bot/message/reply",
            headers=headers,
            data=json.dumps(body).encode("utf-8"),
        )
        print(result.text)
        # 完成後回傳訊息到 Dialogflow
        return {"source": "webhookdata"}
    # 如果收到的 intent 不是 radar
    else:
        # 使用 Dialogflow 產生的回應訊息
        return {"fulfillmentText": f"{reText} ( webhook )"}


run_with_ngrok(app)  # 啟用 ngrok
app.run()

print("------------------------------------------------------------")  # 60個


def webhook(request):
    try:
        req = request.get_json()
        reText = req["queryResult"]["fulfillmentText"]
        intent = req["queryResult"]["intent"]["displayName"]
        replytoken = req["originalDetectIntentRequest"]["payload"]["data"]["replyToken"]
        token = "你的 LINE BOT Access Token"
        img = f"https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png?{time.time_ns()}"
        if intent == "radar":
            headers = {
                "Authorization": "Bearer " + token,
                "Content-Type": "application/json",
            }
            body = {
                "replyToken": replytoken,
                "messages": [
                    {"type": "image", "originalContentUrl": img, "previewImageUrl": img}
                ],
            }
            result = requests.request(
                "POST",
                "https://api.line.me/v2/bot/message/reply",
                headers=headers,
                data=json.dumps(body).encode("utf-8"),
            )
            print(result.text)
            return {"source": "webhookdata"}
        else:
            return {"fulfillmentText": f"{reText} ( webhook )"}
    except:
        print(request.args)


print("------------------------------------------------------------")  # 60個

import google.cloud.dialogflow_v2 as dialogflow
from flask import Flask, request

# 載入 LINE Message API 相關函式庫
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dialogflow_key.json"  # 金鑰 json
project_id = "XXXX"  # dialogflow project id
language = "zh-TW"  # 語系
session_id = "oxxostudio"  # 自訂 session id


# dialogflow 處理自然語言
def dialogflowFn(text):
    session_client = dialogflow.SessionsClient()
    session = session_client.session_path(project_id, session_id)
    text_input = dialogflow.types.TextInput(text=text, language_code=language)
    query_input = dialogflow.types.QueryInput(text=text_input)
    print(query_input)
    try:
        response = session_client.detect_intent(
            session=session, query_input=query_input
        )
        print("input:", response.query_result.query_text)
        print("intent:", response.query_result.intent.display_name)
        print("reply:", response.query_result.fulfillment_text)
        return response.query_result.fulfillment_text
    except:
        return "error"


app = Flask(__name__)


@app.route("/", methods=["POST"])
def linebot():
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        # json 格式化訊息內容
        json_data = json.loads(body)
        access_token = "Access Token"
        secret = "Channel Secret"
        # 確認 token 是否正確
        line_bot_api = LineBotApi(access_token)
        # 確認 secret 是否正確
        handler = WebhookHandler(secret)
        # 加入回傳的 headers
        signature = request.headers["X-Line-Signature"]
        # 綁定訊息回傳的相關資訊
        handler.handle(body, signature)
        # 取得回傳訊息的 Token
        tk = json_data["events"][0]["replyToken"]
        # 取得 LINe 收到的訊息類型
        type = json_data["events"][0]["message"]["type"]
        # 取得 LINE 收到的文字訊息
        if type == "text":
            msg = json_data["events"][0]["message"]["text"]
            # 印出內容
            print(msg)
            # dialogflow 處理後回傳文字
            reply = dialogflowFn(msg)
        else:
            reply = "你傳的不是文字呦～"
        print(reply)
        # 回傳訊息
        line_bot_api.reply_message(tk, TextSendMessage(reply))
    except:
        print(body)
    # 驗證 Webhook 使用，不能省略
    return "OK"


if __name__ == "__main__":
    app.run()

print("------------------------------------------------------------")  # 60個

import google.cloud.dialogflow_v2 as dialogflow

from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError
from linebot.models import MessageEvent, TextMessage, TextSendMessage

# 剛剛下載的金鑰 json
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "dialogflow_key.json"
project_id = "XXXXX"  # dialogflow 的 project id
language = "zh-TW"  # 語系
session_id = "oxxostudio"  # 自訂義的 session id


def dialogflowFn(text):
    # 使用 Token 和 dialogflow 建立連線
    session_client = dialogflow.SessionsClient()
    # 連接對應專案
    session = session_client.session_path(project_id, session_id)
    # 設定語系
    text_input = dialogflow.types.TextInput(text=text, language_code=language)
    # 根據語系取得輸入內容
    query_input = dialogflow.types.QueryInput(text=text_input)
    try:
        # 連線 Dialogflow 取得回應資料
        response = session_client.detect_intent(
            session=session, query_input=query_input
        )
        print("input:", response.query_result.query_text)
        print("intent:", response.query_result.intent.display_name)
        print("reply:", response.query_result.fulfillment_text)
        # 回傳回應的文字
        return response.query_result.fulfillment_text
    except:
        return "error"


def webhook(request):
    # 取得收到的訊息內容
    body = request.get_data(as_text=True)
    try:
        # json 格式化訊息內容
        json_data = json.loads(body)
        access_token = "Access Token"
        secret = "Channel Secret"
        # 確認 token 是否正確
        line_bot_api = LineBotApi(access_token)
        # 確認 secret 是否正確
        handler = WebhookHandler(secret)
        # 加入回傳的 headers
        signature = request.headers["X-Line-Signature"]
        # 綁定訊息回傳的相關資訊
        handler.handle(body, signature)
        # 取得回傳訊息的 Token
        tk = json_data["events"][0]["replyToken"]
        # 取得 LINe 收到的訊息類型
        type = json_data["events"][0]["message"]["type"]
        if type == "text":
            # 取得 LINE 收到的文字訊息
            msg = json_data["events"][0]["message"]["text"]
            # 印出內容
            print(msg)
            reply = dialogflowFn(msg)
        else:
            reply = "你傳的不是文字呦～"
        print(reply)
        # 回傳訊息
        line_bot_api.reply_message(tk, TextSendMessage(reply))
    except:
        print(body)
    # 驗證 Webhook 使用，不能省略
    return "OK"


print("------------------------------------------------------------")  # 60個

url = "https://notify-api.line.me/api/notify"
token = "剛剛複製的權杖"
headers = {"Authorization": "Bearer " + token}  # 設定權杖
data = {"message": "測試一下！"}  # 設定要發送的訊息
# 使用 POST 方法發送訊息
data = requests.post(url, headers=headers, data=data)

print("------------------------------------------------------------")  # 60個

url = "https://notify-api.line.me/api/notify"
token = "剛剛複製的權杖"
headers = {"Authorization": "Bearer " + token}
data = {"message": "測試一下！", "stickerPackageId": "446", "stickerId": "1989"}
data = requests.post(url, headers=headers, data=data)

print("------------------------------------------------------------")  # 60個

url = "https://notify-api.line.me/api/notify"
token = "剛剛複製的權杖"
headers = {"Authorization": "Bearer " + token}
data = {
    "message": "測試一下！",
    "imageThumbnail": "https://steam.oxxostudio.tw/downlaod/python/line-notify-demo.png",
    "imageFullsize": "https://steam.oxxostudio.tw/downlaod/python/line-notify-demo.png",
}
data = requests.post(url, headers=headers, data=data)

print("------------------------------------------------------------")  # 60個

url = "https://notify-api.line.me/api/notify"
# 自己申請的 LINE Notify 權杖
token = "你的 LINE Notify 權杖"
# POST 使用的 headers
headers = {"Authorization": "Bearer " + token}
# POST 使用的 data
data = {
    "message": "從雷達回波看看會不會下雨～",
    "imageThumbnail": "https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png",
    "imageFullsize": "https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png",
}
data = requests.post(url, headers=headers, data=data)

print("------------------------------------------------------------")  # 60個

url = "https://notify-api.line.me/api/notify"
token = "你的 LINE Notify 權杖"
headers = {"Authorization": "Bearer " + token}
radar_img = "https://cwbopendata.s3.ap-northeast-1.amazonaws.com/MSC/O-A0058-003.png"
time_now = str(time.time_ns())  # 取得目前時間
data = {
    "message": "從雷達回波看看會不會下雨～",
    "imageThumbnail": radar_img + "?" + time_now,  # 加上時間參數
    "imageFullsize": radar_img + "?" + time_now,  # 加上時間參數
}
data = requests.post(url, headers=headers, data=data)

print("------------------------------------------------------------")  # 60個


def hello_world(request):
    request_json = request.get_json()
    print(request.args)  # 讀取 GET 方法參數
    print(request.form)  # 讀取 POST 方法參數
    print(request.path)  # 讀取網址
    print(request.method)  # 讀取叫用方法
    if request.args and "message" in request.args:
        return request.args.get("message")
    elif request_json and "message" in request_json:
        return request_json["message"]
    else:
        return f"Hello World!"


print("------------------------------------------------------------")  # 60個


def hello_world(request):
    request_json = request.get_json()
    print(request.args)  # 讀取 GET 方法參數
    print(request.form)  # 讀取 POST 方法參數
    print(request.path)  # 讀取網址
    print(request.method)  # 讀取叫用方法

    headers = {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Headers": "Content-Type",
        "Access-Control-Max-Age": "3600",
    }
    return ("Hello World!", 200, headers)  # 回傳同意跨域的 header


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


# 定義發送 LINE Notify 的函式
def sendLineNotify(msg):
    url = "https://notify-api.line.me/api/notify"
    token = "你的權杖"
    headers = {"Authorization": "Bearer " + token}
    data = {"message": msg}
    image = open("./test.png", "rb")
    imageFile = {"imageFile": image}
    data = requests.post(url, headers=headers, data=data, files=imageFile)


# 抓資料並從LINE傳送
# 測試 requests.post()

url = "https://notify-api.line.me/api/notify"
token = "你的權杖"
headers = {"Authorization": "Bearer " + token}  # 設定權杖
data = {"message": "測試一下！"}  # 設定要發送的訊息

data = requests.post(url, headers=headers, data=data)  # 使用 POST 方法

data = {"message": "測試一下！", "stickerPackageId": "446", "stickerId": "1989"}
data = requests.post(url, headers=headers, data=data)

data = {
    "message": "測試一下！",
    "imageThumbnail": "https://steam.oxxostudio.tw/downlaod/python/line-notify-demo.png",
    "imageFullsize": "https://steam.oxxostudio.tw/downlaod/python/line-notify-demo.png",
}
data = requests.post(url, headers=headers, data=data)

headers = {
    "Authorization": "Bearer " + token,
    "Content-Type": "application/x-www-form-urlencoded",
}
params = {"message": "Python程式送出測試通知訊息"}

response = requests.post(url, headers=headers, params=params)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
