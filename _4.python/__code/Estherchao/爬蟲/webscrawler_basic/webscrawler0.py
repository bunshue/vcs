import requests
from bs4 import BeautifulSoup

response = requests.get(
    "https://ithelp.ithome.com.tw/articles?tab=hot",
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    },
)

# print(response.text)

soup = BeautifulSoup(response.text, "html.parser")
data = soup.select("h3.qa-list__title a")
print(data)
for d in data:
    print(d["href"], d.text)  # 取<a>標籤中的href : d["href"]
    # print(d.("href"), d.text) 要取<a>標籤中的href的不同寫法，it works.

# 6060

# 靜態爬蟲 套件 bs4 (BeautifulSoup4)
# 需要對HTTP 做出請求的庫，叫做request


from bs4 import BeautifulSoup
import requests

# use 「request」 to ask request for certain url，傳送需求，需要對方同意才可以繼續使用該url
# User-Agent(使用者代理)，讓網站認為你是真人
response = requests.get(
    "https://ithelp.ithome.com.tw/m/users/20138060/ironman/3885",
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    },
)

# print(response.headers)

# 資料爬取 要取得網站上的甚麼資料，利用html.parseer(HTML解析器)來解析網站，再來因為我們要取得的是文章標題，所以形式是text。程式碼如下:
soup = BeautifulSoup(response.text, "html.parser")
data = soup.select("h3")
print(soup.title)
# print(soup.head)
print(soup.head.title)
print(soup.head.title.string)
print(soup.select("body.h3"))
print(soup.find_all("href"))
print(data)
# 迴圈爬取
for d in data:
    print(d["href"], d.text)


# 6060

from bs4 import BeautifulSoup
import requests
import os

input_image = input("請輸入要下載的圖片")

response = requests.get(f"https://unsplash.com/s/photos/{input_image}")
soup = BeautifulSoup(response.text, "html.parser")

data = soup.find_all("div", {"class", "sBV1O"})
# print(data)

n = 0
for detail in data:
    n = n + 1
    a = detail.find("a")["href"]

    folder_path = f"../image/{input_image}/"
    img_name = folder_path + f"{n}.jpg"
    r = requests.get(a)
    os.makedirs(folder_path, exist_ok=True)
    with open(img_name, "wb") as f:
        f.write(r.content)
        print("Download:" + img_name + "  .......")

from bs4 import BeautifulSoup
import requests
import os

input_image = input("請輸入要下載的圖片")

response = requests.get(f"https://unsplash.com/s/photos/{input_image}")
soup = BeautifulSoup(response.text, "html.parser")

data = soup.find_all("div", {"class", "sBV1O"})
# print(data)

n = 0
for detail in data:
    n = n + 1
    a = detail.find("a")["href"]

    folder_path = f"../image/{input_image}/"
    img_name = folder_path + f"{n}.jpg"
    r = requests.get(a)
    os.makedirs(folder_path, exist_ok=True)
    with open(img_name, "wb") as f:
        f.write(r.content)
        print("Download:" + img_name + "  .......")


# 6060

from bs4 import BeautifulSoup
import requests
import os

input_image = input("請輸入要下載的圖片")

response = requests.get(f"https://unsplash.com/s/photos/{input_image}")
soup = BeautifulSoup(response.text, "html.parser")

data = soup.find_all("div", {"class", "sBV1O"})

n = 0
for datal in data:
    n = n + 1
    a = datal.find("a")["href"]

    folder_path = f"./images/{input_image}/"  # 資料夾路徑
    img_name = folder_path + f"{n}.jpg"  # 檔案名稱命名規則制定
    r = requests.get(a)
    os.makedirs(folder_path, exist_ok=True)  # 創建 folder_path 這個變數當中的資料路徑的資料夾，並且卻仁存在
    with open(img_name, "wb") as f:  # 打開檔案名(img_name)，透過二進制寫入(wb)，
        f.write(r.content)  # 寫入r讀到的所有資料(request.get(a))
        print("Dowlaad:" + img_name + "  ......")
