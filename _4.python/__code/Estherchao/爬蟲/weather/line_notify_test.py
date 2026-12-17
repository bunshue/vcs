import requests

def line_notify():
    token = "XXXX"
    user_id = "XXXX"

    message = "Hello David! Python LINE Test!"

    url = "https://api.line.me/v2/bot/message/push"

    payload = {"to": user_id, "messages": [{"type": "text", "text": message}]}

    headers = {"Content-Type": "application/json", "Authorization": "Bearer " + token}

    response = requests.post(url, headers=headers, json=payload, timeout=15)

    print(response.text)
    print(response.status_code)

if __name__ == "__main__":
    line_notify()
else:
    print("not sending message")


import sys
sys.exit()

import requests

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
