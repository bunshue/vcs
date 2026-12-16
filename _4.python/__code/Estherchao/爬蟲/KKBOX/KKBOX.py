from bs4 import BeautifulSoup
import requests
import json
import time
import csv

url = "https://kma.kkbox.com/charts/api/v1/daily?category=390&date=2023-07-18&lang=tc&limit=50&terr=tw&type=newrelease"
response = requests.get(url)

data = json.loads(response.text)  ##JSON 轉 python
# print(data)

songlist = data["data"]["charts"]["newrelease"]

csv_filename = "tmp_songs-utf-8-sig.csv"
with open(csv_filename, "w", newline="", encoding="UTF-8-sig") as csvfile:
    # create csv.write
    write = csv.writer(csvfile)
    write.writerow(["排名", "歌名", "連結", "作者", "發行日期"])
    # write the first row
    for song in songlist:
        song_rank = song["rankings"]["this_period"]
        song_name = song["song_name"]
        song_url = song["song_url"]
        song_artist = song["artist_name"]

        song_timestamp = int(song["release_date"])

        song_date = time.strftime("%Y-%m-%d", time.localtime(song_timestamp))

        # print("排名",song_rank)
        # print("歌名",song_name)
        # print("連結",song_url)
        # print("作者",song_artist)
        # print("發行日期",song_date)

        # 透過ajas爬蟲得到的結果寫入
        write.writerow([song_rank, song_name, song_url, song_artist, song_date])

    # # 從歌曲連結取得歌詞
    # song_response = requests.get(song_url)
    # soup = BeautifulSoup(song_response.text,"html.parser")
    # lyric = soup.find('div',{'class':"lyrics"}).text
    # print("歌詞:", lyric)

print("------------------------------------------------------------")  # 60個

from bs4 import BeautifulSoup
import requests

url = "https://kma.kkbox.com/charts/daily/newrelease?cate=390&lang=tc&terr=tw#"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")
print(soup.prettify())

"""
## newrelease on the web, which is in f12>Network>newrelease,is like url of web.it shows nothing at preview,and it just an empty shell,so it cannot fetch data from the server 
## where is the data?
# http is designed to transfer information between networked devices and provides a framework for client/server communication.
#http request contains the HTTP method (mostly get),target url, http request headers,and additional url parameters.
# http response includes information on the request's status (200),the requested content (html,JSON,image...) and optional http headers on how to interpret this content.

AJAX 爬蟲
kkbox give us an empty shell of html framework,and they fill data by js.

#要找到傳遞資料的api
daily?category=.... >preview 
裡面有我們要抓的資料(歌手、歌名、日期等等)

"""
