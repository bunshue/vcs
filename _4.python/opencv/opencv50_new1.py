"""
opencv 集合 新進1 及 零碎的code

"""

from opencv_common import *


import cv2

filename = "face.jpg"

img = cv2.imread(filename)

if img is None:
    raise FileNotFoundError(filename)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 載入分類器
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    raise RuntimeError("無法載入分類器")

# 取得分類分數
faces, rejectLevels, levelWeights = \
    face_cascade.detectMultiScale3(
        gray,
        scaleFactor=1.05,
        minNeighbors=7,
        minSize=(20, 20),
        outputRejectLevels=True
    )

print("找到", len(faces), "張人臉")
print("-" * 50)

for i, (x, y, w, h) in enumerate(faces):

    weight = float(levelWeights[i])
    reject = int(rejectLevels[i])

    print("Face", i)
    print("位置:", x, y, w, h)
    print("rejectLevel:", reject)
    print("levelWeight:", weight)
    print("-" * 50)

    # 畫矩形框
    cv2.rectangle(
        img,
        (x, y),
        (x+w, y+h),
        (0, 255, 0),
        2
    )

    # 標示分數
    cv2.putText(
        img,
        "Face%d: %.2f" % (i, weight),
        (x, max(15, y-5)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 255),
        2
    )

cv2.imshow("Face Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

sys.exit()


import cv2

filename = "face.jpg"

img = cv2.imread(filename)

if img is None:
    raise FileNotFoundError(filename)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

if face_cascade.empty():
    raise RuntimeError("無法載入人臉偵測模型")

for neighbors in [3, 4, 5, 6, 7, 8]:

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.05,
        minNeighbors=neighbors,
        minSize=(20, 20)
    )

    print(
        "minNeighbors =",
        neighbors,
        "找到",
        len(faces),
        "張人臉"
    )

    display = img.copy()

    for x, y, w, h in faces:

        cv2.rectangle(
            display,
            (x, y),
            (x+w, y+h),
            (0, 255, 0),
            2
        )

    # 顯示測試結果
    title = "minNeighbors = %d" % neighbors

    cv2.imshow(title, display)

cv2.waitKey(0)
cv2.destroyAllWindows()


sys.exit()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 人臉辨識（Face Recognition）

filename = "face.jpg"

img = cv2.imread(filename)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 載入人臉偵測模型
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +"haarcascade_frontalface_default.xml")

# 偵測人臉
faces = face_cascade.detectMultiScale(gray,scaleFactor=1.05,minNeighbors=6,minSize=(20, 20))
"""
參數		目前設定	用途
scaleFactor	1.05		控制多尺度搜尋的縮放比例
minNeighbors	3		控制候選偵測框需要多少鄰近支持
minSize		(20,20)		最小偵測尺寸
"""
print("找到", len(faces), "張人臉")

for i, (x, y, w, h) in enumerate(faces):
    # 裁切人臉
    face = img[y:y+h, x:x+w]
    # 儲存人臉
    cv2.imwrite("tmp_face_%d.jpg" % i, face)
    # 畫出人臉位置
    cv2.rectangle(img,(x, y),(x+w, y+h),(0, 255, 0),2)

cv2.imshow("Face Detection", img)

cv2.waitKey(0)
cv2.destroyAllWindows()

sys.exit()


print("------------------------------------------------------------")  # 60個

filename = "face.jpg"

img = cv2.imread(filename)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 載入人臉偵測模型
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades +"haarcascade_frontalface_default.xml")

# 偵測人臉
faces = face_cascade.detectMultiScale(gray,scaleFactor=1.05,minNeighbors=3,minSize=(20, 20))

print("找到", len(faces), "張人臉")

# 顯示圖片
display = img.copy()

for i, (x, y, w, h) in enumerate(faces):
    cv2.rectangle(display,(x, y),(x+w, y+h),(0, 255, 0),2)

    cv2.putText(display,str(i),(x, max(15, y-5)),cv2.FONT_HERSHEY_SIMPLEX,0.6,(0, 255, 255),2)

selected = []

# 滑鼠事件
def mouse_callback(event, mx, my, flags, param):
    # print(event, mx, my, end="\t")
    # event = 0 無案件
    # event = 1 滑鼠左鍵
    # event = 2 滑鼠右鍵
    # event = 3 滑鼠中鍵

    if event != cv2.EVENT_LBUTTONDOWN:
        return

    if len(selected) >= 2:
        return

    # 優先選取滑鼠位置內最小的偵測框
    candidates = []
    
    for i, (x, y, w, h) in enumerate(faces):
        if x <= mx < x+w and y <= my < y+h:
            candidates.append((w*h, i))
            print("你選了圖片 :",i, mx, my)
        else:
            print("沒點到圖片 :",i)

    if not candidates:
        return

    i = min(candidates)[1]
    # print(i)

    if i in selected:
        return

    selected.append(i)

    x, y, w, h = faces[i]

    # 裁切原始人臉
    face = img[y:y+h, x:x+w]

    # 統一尺寸
    face = cv2.resize(face,(200, 200),interpolation=cv2.INTER_CUBIC)

    pic_filename = "selected_face_%d.jpg" % len(selected)

    cv2.imwrite(pic_filename, face)

    print("已存檔 :", pic_filename)

    # 顯示裁切結果
    cv2.imshow("Selected Face %d" % len(selected), face)

    # 修改選中框的顏色
    cv2.rectangle(display,(x, y),(x+w, y+h),(0, 0, 255),2)

    cv2.imshow("Select Faces", display)


cv2.namedWindow("Select Faces")

cv2.setMouseCallback("Select Faces",mouse_callback)

cv2.imshow("Select Faces", display)

print("請用滑鼠選取兩張人臉")

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個


def calculate_sharpness(filename):

    # 讀取圖片
    img = cv2.imread(filename)

    # 轉成灰階
    gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    # 計算 Laplacian
    laplacian = cv2.Laplacian(gray,cv2.CV_64F)

    # 計算變異數
    sharpness = laplacian.var()

    return sharpness


# 第一張人臉
score1 = calculate_sharpness("selected_face_1.jpg")

# 第二張人臉
score2 = calculate_sharpness("selected_face_2.jpg")

print("Face 1 sharpness:", score1)
print("Face 2 sharpness:", score2)

if score1 > score2:
    print("Face 1 的邊緣變化比較強")

elif score2 > score1:
    print("Face 2 的邊緣變化比較強")

else:
    print("兩張圖片的分數相同")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 測試 cv2.fitLine()

# cv2.fitLine() 函式可以用來對一組 2D 或 3D 點進行直線擬合（最小二乘法或 M-estimator 演算法）

# 1. 準備一組 2D 點（範例：略微帶有雜訊的直線上的點）
points = np.array([
    [10, 15],
    [20, 28],
    [30, 42],
    [40, 50],
    [50, 65]
], dtype=np.float32)

# 2. 進行直線擬合
# 將 points 轉成 OpenCV 要求的 shape: (N, 1, 2) 或 (N, 2)
rows, cols = 300, 300
output = cv2.fitLine(points, cv2.DIST_L2, 0, 0.01, 0.01)

vx, vy, x0, y0 = output[0][0], output[1][0], output[2][0], output[3][0]

# 3. 根據單位向量與點，計算畫出直線的兩個端點
# 假設從 x = 0 到 x = 300
t1 = (0 - x0) / vx
t2 = (cols - x0) / vx
pt1 = (int(x0 + t1 * vx), int(y0 + t1 * vy))
pt2 = (int(x0 + t2 * vx), int(y0 + t2 * vy))

# 4. 在空白畫布上繪製結果
img = np.zeros((rows, cols, 3), dtype=np.uint8)

# 畫出原始點
for p in points:
    cv2.circle(img, (int(p[0]), int(p[1])), 8, (0, 0, 255), -1)

# 畫出擬合的直線
cv2.line(img, pt1, pt2, (0, 255, 0), 2)

cv2.imshow('FitLine Example', img)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 01")
print("練習組合成一張大圖 picasa效果")

add_filename1 = "D:/_git/vcs/_4.python/_data/elephant.jpg"
add_filename2 = "D:/_git/vcs/_4.python/_data/bear.jpg"
add_filename3 = "D:/_git/vcs/_4.python/_data/panda.jpg"

image1 = cv2.imread(add_filename1)  # 彩色讀取
image2 = cv2.imread(add_filename2)  # 彩色讀取
image3 = cv2.imread(add_filename3)  # 彩色讀取

image1 = cv2.resize(image1, (image1.shape[1] // 2, image1.shape[0] // 2))
image2 = cv2.resize(image2, (image2.shape[1] // 2, image2.shape[0] // 2))
image3 = cv2.resize(image3, (image3.shape[1] // 3, image3.shape[0] // 3))

output = np.zeros((768, 1024, 3), dtype="uint8")  # 設定合成的影像為一張全黑的畫布

x_st = 50
y_st = 50
w, h = image1.shape[1], image1.shape[0]
# 設定 output 的某個區域為即時影像 image 的某區域
output[y_st : y_st + h, x_st : x_st + w] = image1[0:h, 0:w]

x_st = 300
y_st = 150
w, h = image2.shape[1], image2.shape[0]
# 設定 output 的某個區域為即時影像 image 的某區域
output[y_st : y_st + h, x_st : x_st + w] = image2[0:h, 0:w]

x_st = 350
y_st = 350
w, h = image3.shape[1], image3.shape[0]
# 設定 output 的某個區域為即時影像 image 的某區域
output[y_st : y_st + h, x_st : x_st + w] = image3[0:h, 0:w]

plt.imshow(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 02")

filename_lena_color = "D:/_git/vcs/_4.python/opencv/data/lena_color.png"

image1 = cv2.imread(filename_lena_color)  # 彩色讀取

# 建立mask
mask = np.zeros(image1.shape[:2], np.uint8)
bgdModel = np.zeros((1, 65), np.float64)
fgdModel = np.zeros((1, 65), np.float64)

rect = (50, 50, 400, 400)
cv2.grabCut(image1, mask, rect, bgdModel, fgdModel, 5, cv2.GC_INIT_WITH_RECT)
mask2 = np.where((mask == 2) | (mask == 0), 0, 1).astype("uint8")

image3 = image1 * mask2[:, :, np.newaxis]

plt.figure(figsize=(12, 8))

plt.subplot(221)
plt.imshow(cv2.cvtColor(image1, cv2.COLOR_BGR2RGB))
plt.title("原圖")

plt.subplot(222)
plt.imshow(mask)
plt.title("mask")

plt.subplot(223)
plt.imshow(mask2)
plt.title("mask2")

plt.subplot(224)
plt.imshow(cv2.cvtColor(image3, cv2.COLOR_BGR2RGB))
plt.title("result")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 03")

filename_lena_color = "D:/_git/vcs/_4.python/opencv/data/lena_color.png"

o = cv2.imread(filename_lena_color)  # 彩色讀取

image2 = cv2.cvtColor(o, cv2.COLOR_BGR2RGB)

mask = np.zeros(o.shape[:2], np.uint8)
bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)
rect = (50, 50, 400, 500)
cv2.grabCut(o, mask, rect, bgd, fgd, 5, cv2.GC_INIT_WITH_RECT)

mask2 = cv2.imread("images/mask.png", 0)  # 彩色讀取

mask2Show = cv2.imread("images/mask.png", -1)  # 彩色讀取

mask[mask2 == 0] = 0
mask[mask2 == 255] = 1
mask, bgd, fgd = cv2.grabCut(o, mask, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
mask = np.where((mask == 2) | (mask == 0), 0, 1).astype("uint8")
ogc = o * mask[:, :, np.newaxis]

plt.figure(figsize=(12, 8))

plt.subplot(121)
plt.imshow(cv2.cvtColor(mask2Show, cv2.COLOR_BGR2RGB))

plt.subplot(122)
plt.imshow(cv2.cvtColor(ogc, cv2.COLOR_BGR2RGB))

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 04")

filename_lena_color = "D:/_git/vcs/_4.python/opencv/data/lena_color.png"

o = cv2.imread(filename_lena_color)  # 彩色讀取

bgd = np.zeros((1, 65), np.float64)
fgd = np.zeros((1, 65), np.float64)

mask2 = np.zeros(o.shape[:2], np.uint8)
mask2[30:512, 50:400] = 3
mask2[50:300, 150:200] = 1
cv2.grabCut(o, mask2, None, bgd, fgd, 5, cv2.GC_INIT_WITH_MASK)
mask2 = np.where((mask2 == 2) | (mask2 == 0), 0, 1).astype("uint8")
ogc = o * mask2[:, :, np.newaxis]

plt.figure(figsize=(12, 8))

plt.subplot(121)
plt.imshow(cv2.cvtColor(o, cv2.COLOR_BGR2RGB))

plt.subplot(122)
plt.imshow(cv2.cvtColor(ogc, cv2.COLOR_BGR2RGB))

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("對比度 / 亮度")

image = cv2.imread(filename1)  # 彩色讀取

contrast = 30
brightness = 50

# 對比度亮度 轉換公式
# new_image = old_image * (contrast / 127 + 1) - contrast + brightness
output = image * (contrast / 127 + 1) - contrast + brightness

# 調整後的數值大多為浮點數，且可能會小於 0 或大於 255
# 為了保持像素色彩區間為 0～255 的整數，所以再使用 np.clip() 和 np.uint8() 進行轉換
output = np.clip(output, 0, 255)
output = np.uint8(output)

plt.subplot(121)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖")

plt.subplot(122)
plt.imshow(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
plt.title("對比度 : " + str(contrast) + "\n亮度 : " + str(brightness))

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 32 logo處理")

logo_filename = "D:/_git/vcs/_4.python/opencv/data/opencv_logo.png"

image = cv2.imread(logo_filename, cv2.IMREAD_UNCHANGED)  # 彩色讀取
image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)  # 因為是 jpg，要轉換顏色為 BGRA
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 轉灰階

plt.subplot(131)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖")

H = image.shape[0]  # 取得圖片高度
W = image.shape[1]  # 取得圖片寬度

# 依序取出圖片中每個像素
for x in range(W):
    for y in range(H):
        if gray[y, x] > 200:
            image[y, x, 3] = 255 - gray[y, x]
            # 如果該像素的灰階度大於 200，調整該像素的透明度
            # 使用 255 - gray[y, x] 可以將一些邊緣的像素變成半透明，避免太過鋸齒的邊緣

plt.subplot(132)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("logo處理1")

image = cv2.imread(logo_filename, cv2.IMREAD_UNCHANGED)  # 彩色讀取
image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 轉灰階

H = image.shape[0]  # 取得圖片高度
W = image.shape[1]  # 取得圖片寬度

# 依序取出圖片中每個像素
for x in range(W):
    for y in range(H):
        if gray[y, x] > 200:
            image[y, x] = [0, 255, 255, 255]  # 亮色改成黃色

plt.subplot(133)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("logo處理2")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 34")

filename1t = "D:/_git/vcs/_4.python/opencv/data/RGB_R.png"
filename2t = "D:/_git/vcs/_4.python/opencv/data/RGB_G.png"

bg = cv2.imread(filename1t, cv2.IMREAD_UNCHANGED)  # 彩色讀取
bg = cv2.cvtColor(bg, cv2.COLOR_BGR2BGRA)  # 轉 BGRA

image = cv2.imread(filename2t, cv2.IMREAD_UNCHANGED)  # 彩色讀取
image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)  # 轉 BGRA

H = image.shape[0]  # 取得圖片高度
W = image.shape[1]  # 取得圖片寬度

for x in range(W):
    for y in range(H):
        r = image[y, x, 2]  # 取得該像素的紅色值
        g = image[y, x, 1]  # 取得該像素的綠色值
        b = image[y, x, 0]  # 取得該像素的藍色值
        if r > 20 and r < 80 and g < 190 and g > 110 and b < 150 and b > 60:
            image[y, x] = bg[y, x]  # 如果在範圍內的顏色，換成背景圖的像素值

plt.subplot(121)
plt.imshow(cv2.cvtColor(bg, cv2.COLOR_BGR2RGB))
plt.title("bg")

plt.subplot(122)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("image")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 37")

image1 = cv2.imread(filename_lena_color)  # 彩色讀取
image2 = cv2.imread(filename_lena_gray)  # 彩色讀取

H, W = image1.shape[:2]

for i in range(W):
    image1[:, i, 0] = image1[:, i, 0] * ((300 - i) / 300) + image2[:, i, 0] * (
        i / 300
    )  # 藍色按照比例混合
    image1[:, i, 1] = image1[:, i, 1] * ((300 - i) / 300) + image2[:, i, 1] * (
        i / 300
    )  # 紅色按照比例混合
    image1[:, i, 2] = image1[:, i, 2] * ((300 - i) / 300) + image2[:, i, 2] * (
        i / 300
    )  # 綠色按照比例混合

image = image1.astype("float32") / 255  # 如果要使用 imshow 必須要轉換類型

plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("xxxx")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 38 加上logo")

logo_filename = "D:/_git/vcs/_4.python/opencv/data/opencv_logo.png"

mona = cv2.imread(filename1)  # 彩色讀取

# 使用 cv2.IMREAD_UNCHANGED 讀取 png，保留 alpha 色版
logo = cv2.imread(logo_filename, cv2.IMREAD_UNCHANGED)  # 彩色讀取

mona_w = mona.shape[1]  # 蒙娜麗莎寬度
mona_h = mona.shape[0]  # 蒙娜麗莎高度
logo_w = logo.shape[1]  # logo 寬度
logo_h = logo.shape[0]  # logo 高度
dh = int((mona_h - logo_h) / 2)  # 如果 logo 要垂直置中，和上方的距離
h = dh + logo_h  # 計算蒙娜麗莎裡，logo 所在的高度位置

# 透過迴圈，根據背景透明度，計算出該像素的顏色
for i in range(logo_w):
    mona[dh:h, i, 0] = mona[dh:h, i, 0] * (1 - logo[:, i, 3] / 255) + logo[:, i, 0] * (
        logo[:, i, 3] / 255
    )
    mona[dh:h, i, 1] = mona[dh:h, i, 1] * (1 - logo[:, i, 3] / 255) + logo[:, i, 1] * (
        logo[:, i, 3] / 255
    )
    mona[dh:h, i, 2] = mona[dh:h, i, 2] * (1 - logo[:, i, 3] / 255) + logo[:, i, 2] * (
        logo[:, i, 3] / 255
    )

image = mona.astype("float32") / 255  # 如果要使用 imshow 必須要轉換類型

plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("xxxx")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 89 將一彩圖做RGB分離")

rgb512_filename = "D:/_git/vcs/_4.python/opencv/data/rgb512.bmp"

image = cv2.imread(rgb512_filename, cv2.IMREAD_COLOR)  # 彩色讀取

# 得到三個顏色通道
b = image[:, :, 0]
g = image[:, :, 1]
r = image[:, :, 2]

# 顯示三個顏色通道
cvshow("B", b)
cvshow("G", g)
cvshow("R", r)

# 8位圖轉換為 浮點型
fimage = image / 255.0
fb = fimage[:, :, 0]
fg = fimage[:, :, 1]
fr = fimage[:, :, 2]

# 顯示三個顏色
cvshow("f B", fb)
cvshow("f G", fg)
cvshow("f R", fr)

plt.subplot(131)
plt.imshow(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
plt.title("B")

plt.subplot(132)
plt.imshow(cv2.cvtColor(g, cv2.COLOR_BGR2RGB))
plt.title("G")

plt.subplot(133)
plt.imshow(cv2.cvtColor(r, cv2.COLOR_BGR2RGB))
plt.title("R")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 91")

temp = cv2.imread(filename2, cv2.IMREAD_GRAYSCALE)  # 灰階讀取
print(temp.shape)

tempHt, tempWd = temp.shape
print(tempHt, tempWd)

height, width = temp.shape[:2]

array = temp.reshape(1, -1)

print(array.shape)

EM_sum = np.double(np.sum(array[0]))
print(EM_sum)

square_arr = np.square(array[0])
EM2_sum = np.double(np.sum(square_arr))
print(EM2_sum)

product_array = temp.reshape(1, -1)
_sum = np.double(np.sum(product_array[0]))

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 103")
# 直方圖比對


def histogram_match(src, dst):
    res = np.zeros_like(dst)
    cdf_src = np.zeros((3, 256))
    cdf_dst = np.zeros((3, 256))
    cdf_res = np.zeros((3, 256))
    kw = dict(bins=256, range=(0, 256), density=True)  # normed 改成 density

    for ch in (0, 1, 2):
        hist_src, _ = np.histogram(src[:, :, ch], **kw)
        hist_dst, _ = np.histogram(dst[:, :, ch], **kw)
        cdf_src[ch] = np.cumsum(hist_src)
        cdf_dst[ch] = np.cumsum(hist_dst)
        index = np.searchsorted(cdf_src[ch], cdf_dst[ch], side="left")
        np.clip(index, 0, 255, out=index)
        res[:, :, ch] = index[dst[:, :, ch]]
        hist_res, _ = np.histogram(res[:, :, ch], **kw)
        cdf_res[ch] = np.cumsum(hist_res)

    return res, (cdf_src, cdf_dst, cdf_res)


src = cv2.imread("data/autumn.jpg")  # 彩色讀取
dst = cv2.imread("data/summer.jpg")  # 彩色讀取

res, cdfs = histogram_match(src, dst)

# 直方圖比對結果
fig = plt.figure(figsize=(10, 6))
fig.subplots_adjust(0, 0, 1, 1, 0, 0)
ax1 = plt.subplot2grid((5, 6), (0, 0), 3, 3)
ax2 = plt.subplot2grid((5, 6), (0, 3), 3, 3)
ax1.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))  # 先轉換成RGB再顯示
ax2.imshow(cv2.cvtColor(res, cv2.COLOR_BGR2RGB))  # 先轉換成RGB再顯示
ax1.axis("off")
ax2.axis("off")
axb = plt.subplot2grid((5, 6), (3, 0), 2, 2)
axg = plt.subplot2grid((5, 6), (3, 2), 2, 2)
axr = plt.subplot2grid((5, 6), (3, 4), 2, 2)

axg.set_yticklabels([])
axr.set_yticklabels([])

for ax, cdf in zip((axb, axg, axr), zip(*cdfs)):
    ax.plot(cdf[0], alpha=0.6, label="src", ls="--")
    ax.plot(cdf[1], alpha=0.6, label="dst", ls=":")
    ax.plot(cdf[2], alpha=0.6, label="res")
    ax.set_xlim(0, 256)
    ax.set_ylim(0, 1.1)

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 106")

# 圖形識別
# 用Hough變換檢驗直線和圓

# scpy2.opencv.hough_demo：霍夫變換示範程式，可透過界面調節函數的所有參數。

# 檢驗線段
# 用r和θ表示的直線

x = [-2, 5]
y = [5, -1]

from sympy import Point
from sympy import Line

line = Line(Point(x[0], y[0]), Point(x[1], y[1]))
seg = line.perpendicular_segment(Point(0, 0))

plt.plot([seg.p1.x, seg.p2.x], [seg.p1.y, seg.p2.y], "--o", color="gray")

from matplotlib.patches import Wedge

angle = np.rad2deg(np.arctan2(float(seg.p2.y), float(seg.p2.x)))
theta = Wedge((0, 0), 1, 0, angle, alpha=0.3)
# plt.add_patch(theta)
plt.text(1, 0.5, r"$\theta$", fontsize="large")
plt.text(0.8, 1.1, r"$r$", fontsize="large")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 107")

# 霍夫變換示意圖
k = 1.2
b = 3

xn, yn = 4, 3

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3))
xs = np.linspace(0, 5, 4)
ys = xs * k + b

for x0, y0 in zip(xs, ys):
    ax1.plot(x0, y0, "o")

ax1.plot(xn, yn, ">")
ax1.margins(0.1, 0.1)

theta = np.linspace(0, np.pi, 100)
for x0, y0 in zip(xs, ys):
    r = x0 * np.cos(theta) + y0 * np.sin(theta)
    ax2.plot(theta, r)

r = xn * np.cos(theta) + yn * np.sin(theta)
ax2.plot(theta, r, "--")
ax2.set_xlim(0, np.max(theta))

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 110")

# 無 SURF() 函數
# SURF特征比對

# SURF()找到的關鍵點和每個關鍵點的局部圖形

filename3 = "D:/_git/vcs/_4.python/opencv/data/lena_color.jpg"
img_gray1 = cv2.imread(filename3, cv2.IMREAD_GRAYSCALE)  # 灰階讀取

surf = cv2.SURF(2000, 2)
key_points1 = surf.detect(img_gray1)
key_points1.sort(key=lambda kp: kp.size, reverse=True)

img_color1 = cv2.cvtColor(img_gray1, cv2.COLOR_GRAY2RGB)
cv2.drawKeypoints(
    img_color1,
    key_points1[:25],
    img_color1,
    color=BLUE,
    flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS,
)

from scpy2.utils.image import concat_keypoints

img_keypoints = concat_keypoints(img_gray1, key_points1[:25], 5, 5, scale=2)
# %array_image img_color1; img_keypoints

print("------------------------------")  # 30個

_, features1 = surf.compute(img_gray1, key_points1)
cc = features1.shape
print(cc)

# (145, 128)

img_gray2 = cv2.imread("dat/lena2.jpg", cv2.IMREAD_GRAYSCALE)  # 灰階讀取
img_color2 = cv2.cvtColor(img_gray2, cv2.COLOR_GRAY2RGB)
surf2 = cv2.SURF(2000, 2)
key_points2, features2 = surf2.detectAndCompute(img_gray2, None)

FLANN_INDEX_KDTREE = 1
index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
search_params = dict(checks=100)

fbm = cv2.FlannBasedMatcher(index_params, search_params)
match_list = fbm.knnMatch(features1, features2, k=1)

m = match_list[0][0]

# %C m.distance; m.queryIdx; m.trainIdx

# 請讀者思考如何利用下面程式得到的matrix矩陣將變形之後的圖形復原成原始圖形。

key_positions1 = np.array([kp.pt for kp in key_points1])
key_positions2 = np.array([kp.pt for kp in key_points2])

index1 = np.array([m[0].queryIdx for m in match_list])
index2 = np.array([m[0].trainIdx for m in match_list])

distances = np.array([m[0].distance for m in match_list])

best_index = np.argsort(distances)[:50]
matched_positions1 = key_positions1[index1[best_index]]
matched_positions2 = key_positions2[index2[best_index]]

matrix, mask = cv2.findHomography(matched_positions1, matched_positions2, cv2.RANSAC)

# scpy2.opencv.surf_demo：SURF圖形比對示範程式。
# 用滑鼠修改右側圖形的四個角的位置計算出透視變換之後的圖形，
# 然後在原始圖形和變換之後的圖形之間搜尋比對點，並計算透視變換的矩陣。

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("opencv 117")

cv_img = cv2.imread(filename1)  # 彩色讀取

width = cv_img.shape[1]
height = cv_img.shape[0]
print(width)
print(height)

img = Image.open(filename1)

mask = np.zeros([10, 5, 3], dtype=np.uint8)
# print(mask)
occlusion = np.logical_not(mask[:, :, -1]).astype(np.uint8)

# print(mask)

# mask[:, :, i] = mask[:, :, i] * occlusion
# occlusion = np.logical_and(occlusion, np.logical_not(mask[:, :, i]))

print("------------------------------------------------------------")  # 60個
print("-------------------- ----------------------------------------")  # 60個
# OpenCV 運算
print("------------------------------------------------------------")  # 60個

src = cv2.imread(filename2)  # 彩色讀取

channels = cv2.mean(src)  # 計算影像各通道的均值
print(f"均值   = \n{channels}")

mean, std = cv2.meanStdDev(src)  # 計算影像各通道的標準差
print(f"均值   = \n{mean}")
print(f"標準差 = \n{std}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 讀取某點的灰階/RGB值

pt_y = 169
pt_x = 118

img = cv2.imread(filename1, cv2.IMREAD_GRAYSCALE)  # 灰階讀取
px = img[pt_y, pt_x]  # 讀px點

print(type(px))
print(f"BGR = {px}")

img = cv2.imread(filename1)  # 彩色讀取
px = img[pt_y, pt_x]  # 讀px點
print(type(px))
print(f"BGR = {px}")

pt_y = 169
pt_x = 118
img = cv2.imread(filename1)  # 彩色讀取

blue = img[pt_y, pt_x, 0]  # 讀 B 通道值
green = img[pt_y, pt_x, 1]  # 讀 G 通道值
red = img[pt_y, pt_x, 2]  # 讀 R 通道值
print(f"BGR = {blue}, {green}, {red}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 修改影像的RGB值

pt_y = 169
pt_x = 118
img = cv2.imread(filename1)  # 彩色讀取
px = img[pt_y, pt_x]  # 讀取 px 點
print(f"更改前BGR = {px}")
px = [255, 255, 255]  # 修改 px 點
print(f"更改後BGR = {px}")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個
# OpenCV_06_影像處理
print("------------------------------------------------------------")  # 60個

print("修改圖片的像素值 灰階")

img = cv2.imread(filename1, cv2.IMREAD_GRAYSCALE)  # 灰色讀取
print(img.shape)

for y in range(0, img.shape[0], 5):
    for x in range(0, img.shape[1], 5):
        img[y, x] = 127

plt.subplot(121)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))  # 先轉換成RGB再顯示
plt.title("灰階")
plt.axis("off")

print("修改圖片的像素值 彩色")

img = cv2.imread(filename1)  # 彩色讀取
print(img.shape)

for y in range(0, img.shape[0], 5):
    for x in range(0, img.shape[1], 5):
        img[y, x] = [255, 0, 0]

plt.subplot(122)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))  # 先轉換成RGB再顯示
plt.title("彩色")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

img = cv2.imread(filename1)  # 彩色讀取
cv2.imshow("Peony", img)

# ROI大小區塊建立馬賽克
w, h = 100, 70
face = np.random.randint(0, 256, size=(h, w, 3))  # 馬賽克效果
img[30 : 30 + h, 180 : 180 + w] = face  # ROI, 先高後寬

cv2.imshow("Face", img)

cv2.waitKey()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個

big = cv2.imread(filename2)  # 彩色讀取  # 大圖

small = cv2.imread(filename1)  # 彩色讀取  # 小圖

roi = small[110:200, 130:220]  # ROI, 先高後寬

big[110:200, 70:160] = roi  # 小圖貼到大圖上

cv2.imshow("Image", big)

cv2.waitKey()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
# cv2.grabCut 影像擷取 ST
print("------------------------------------------------------------")  # 60個

src = cv2.imread(filename2)  # 彩色讀取

mask = np.zeros(src.shape[:2], np.uint8)  # 建立遮罩, 大小和src相同
bgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
fgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
rect = (150, 50, 200, 480)  # 建立ROI區域
# 呼叫grabCut()進行分割, 迭代 3 次, 回傳mask1

# 其實mask1 = mask, 因為mask也會同步更新
mask1, bgd, fgd = cv2.grabCut(src, mask, rect, bgdModel, fgdModel, 3, cv2.GC_INIT_WITH_RECT)

# 將 0, 2設為0 --- 1, 3設為1
mask2 = np.where((mask1 == 0) | (mask1 == 2), 0, 1).astype("uint8")
dst = src * mask2[:, :, np.newaxis]  # 計算輸出影像

plt.subplot(121)
plt.imshow(cv2.cvtColor(src, cv2.COLOR_BGR2RGB))
plt.title("原圖")
plt.axis("off")

dst = cv2.rectangle(dst, rect, RED, 2)

plt.subplot(122)
plt.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))
plt.title("擷取影像")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個

src = cv2.imread("data/tmp1/hung.jpg")  # 彩色讀取

mask = np.zeros(src.shape[:2], np.uint8)  # 建立遮罩, 大小和src相同
bgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
fgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
rect = (10, 30, 380, 360)  # 建立ROI區域
# 呼叫grabCut()進行分割
cv2.grabCut(src, mask, rect, bgdModel, fgdModel, 3, cv2.GC_INIT_WITH_RECT)

# NG
maskpict = cv2.imread("data/tmp1/hung_mask.jpg")  # 彩色讀取
newmask = cv2.imread("data/tmp1/hung_mask.jpg", cv2.IMREAD_GRAYSCALE)  # 灰階讀取

mask[newmask == 0] = 0  # 白色內容則確定是前景
mask[newmask == 255] = 1  # 黑色內容則確定是背景
cv2.grabCut(src, mask, None, bgdModel, fgdModel, 3, cv2.GC_INIT_WITH_MASK)
mask = np.where((mask == 0) | (mask == 2), 0, 1).astype("uint8")
dst = src * mask[:, :, np.newaxis]  # 計算輸出影像

plt.subplot(131)
plt.imshow(cv2.cvtColor(src, cv2.COLOR_BGR2RGB))
plt.title("原圖")
plt.axis("off")

plt.subplot(132)
plt.imshow(cv2.cvtColor(maskpict, cv2.COLOR_BGR2RGB))
plt.title("遮罩影像")
plt.axis("off")

plt.subplot(133)
plt.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))
plt.title("擷取影像")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename3 = "D:/_git/vcs/_4.python/opencv/data/lena_color.jpg"
src = cv2.imread(filename3)  # 彩色讀取

bgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
fgdModel = np.zeros((1, 65), np.float64)  # 建立內部用暫時計算陣列
rect = (30, 30, 280, 280)  # 建立ROI區域
mask = np.zeros(src.shape[:2], np.uint8)  # 建立遮罩, 大小和src相同
mask[30:324, 30:300] = 3
mask[90:200, 90:200] = 1
# 呼叫grabCut()進行分割, 迭代 3 次, 回傳mask1
# 其實mask1 = mask, 因為mask也會同步更新
mask1, bgd, fgd = cv2.grabCut(
    src, mask, None, bgdModel, fgdModel, 3, cv2.GC_INIT_WITH_MASK
)
# 將 0, 2設為0 --- 1, 3設為1
mask2 = np.where((mask1 == 0) | (mask1 == 2), 0, 1).astype("uint8")
dst = src * mask2[:, :, np.newaxis]  # 計算輸出影像

plt.subplot(121)
plt.imshow(cv2.cvtColor(src, cv2.COLOR_BGR2RGB))
plt.title("原圖")
plt.axis("off")

plt.subplot(122)
plt.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))
plt.title("擷取影像")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個
# cv2.grabCut 影像擷取 SP
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
# 全景圖 ST
print("------------------------------------------------------------")  # 60個

"""
filename1p = "D:/_git/vcs/_4.python/_data/penguin3.jpg"
filename2p = "D:/_git/vcs/_4.python/_data/penguin4.jpg"
output_filename = "tmp_penguin_all.jpg"
filenames = [filename1p, filename2p]
"""

filename1p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF1.jpg"
filename2p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF2.jpg"
filename3p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF3.jpg"
filename4p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF4.jpg"
filename5p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF5.jpg"
filename6p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF6.jpg"
filename7p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF7.jpg"
filename8p = "D:/_git/vcs/_1.data/______test_files1/_image_processing/SF8.jpg"
output_filename = "tmp_SF_all.jpg"
filenames = [
    filename1p,
    filename2p,
    filename3p,
    filename4p,
    filename5p,
    filename6p,
    filename7p,
    filename8p,
]

img_arr = []
for filename in filenames:
    image = cv2.imread(filename)  # 彩色讀取
    img_arr.append(image)

stitcher = cv2.Stitcher_create()
status, pano = stitcher.stitch(img_arr)
if status == cv2.Stitcher_OK:
    cv2.namedWindow("image", cv2.WINDOW_NORMAL)
    cv2.imshow("image", pano)
    cv2.imwrite(output_filename, pano)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    print("done")
else:
    print("error: {}".format(status))

print("------------------------------------------------------------")  # 60個
# 全景圖 SP
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
# cv2.selectROI ST
print("------------------------------------------------------------")  # 60個

print("OpenCV selectROI 之使用")

image = cv2.imread(filename2)  # 彩色讀取

roi = cv2.selectROI("image", image)
print("選取區域 :", roi)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
# cv2.selectROI SP
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
# Two Frames ST
print("------------------------------------------------------------")  # 60個

video_filename = "D:/_git/vcs/_4.python/opencv/data/_video/billiards_video.avi"

cap = cv2.VideoCapture(video_filename)  # 開啟影片

W = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
H = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)
length = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)

print("W :", W)
print("H :", H)
print("frames :", frames)
print("fps :", fps)
print("length :", length, "秒")

if not cap.isOpened():
    print("開啟影片失敗")
    sys.exit()

frameNum = 0

while True:
    # 获取一帧
    ret, frame = cap.read()  # 從影片擷取一張影像
    frameNum += 1
    if ret == True:
        frame = cv2.resize(frame, (W // 3, H // 3))
        tempframe = frame
        if frameNum == 1:  # 第1張圖
            previousframe = cv2.cvtColor(tempframe, cv2.COLOR_BGR2GRAY)  # 轉灰階

        if frameNum >= 2:  # 第2張圖以後
            currentframe = cv2.cvtColor(tempframe, cv2.COLOR_BGR2GRAY)  # 轉灰階
            currentframe = cv2.absdiff(currentframe, previousframe)
            median = cv2.medianBlur(currentframe, 3)
            thresh = 20  # 定義閾值, 閾值以上為全白255, 閾值以下為全黑0
            ret, threshold_frame = cv2.threshold(
                currentframe, thresh, maxval, cv2.THRESH_BINARY
            )  # 二值化處理
            gauss_image = cv2.GaussianBlur(threshold_frame, (3, 3), 0)  # 執行高斯模糊化

            cv2.imshow("Original", frame)
            cv2.imshow("Frame", currentframe)
            cv2.imshow("medianBlur", median)
            cv2.imshow("threshold_frame", threshold_frame)
            cv2.imshow("GaussianBlur", gauss_image)

            # 按键盘上的Q键退出
            if cv2.waitKey(33) & 0xFF == ord("q"):
                break
        previousframe = cv2.cvtColor(tempframe, cv2.COLOR_BGR2GRAY)  # 轉灰階
    else:
        print("播放結束")
        break

cap.release()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
# Two Frames SP
print("------------------------------------------------------------")  # 60個



print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
# cv2.inpaint 影像修復 ST
print("------------------------------------------------------------")  # 60個

# 修復影像 inpaint

fail_filename = "D:/_git/vcs/_4.python/opencv/data/elephant_fail.jpg"

lisa = cv2.imread("data/mona_fail1.jpg")  # 彩色讀取

thresh = 250  # 定義閾值, 閾值以上為全白255, 閾值以下為全黑0
ret, mask = cv2.threshold(lisa, thresh, maxval, cv2.THRESH_BINARY)  # 二值化處理

# 遮罩處理, 適度增加要處理的表面
kernal = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask = cv2.dilate(mask, kernal)
dst = cv2.inpaint(lisa, mask[:, :, -1], 5, cv2.INPAINT_NS)

plt.subplot(131)
plt.imshow(cv2.cvtColor(lisa, cv2.COLOR_BGR2RGB))
plt.title("原圖")
plt.axis("off")

plt.subplot(132)
plt.imshow(cv2.cvtColor(mask, cv2.COLOR_BGR2RGB))
plt.title("遮罩影像")
plt.axis("off")

plt.subplot(133)
plt.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))
plt.title("影像修復結果")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

lisa = cv2.imread("data/mona_fail2.jpg")  # 彩色讀取

thresh = 250  # 定義閾值, 閾值以上為全白255, 閾值以下為全黑0
ret, mask = cv2.threshold(lisa, thresh, maxval, cv2.THRESH_BINARY)  # 二值化處理

# 遮罩處理, 適度增加要處理的表面
kernal = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
mask = cv2.dilate(mask, kernal)
dst = cv2.inpaint(lisa, mask[:, :, -1], 5, cv2.INPAINT_TELEA)

plt.subplot(131)
plt.imshow(cv2.cvtColor(lisa, cv2.COLOR_BGR2RGB))
plt.title("原圖")
plt.axis("off")

plt.subplot(132)
plt.imshow(cv2.cvtColor(mask, cv2.COLOR_BGR2RGB))
plt.title("遮罩影像")
plt.axis("off")

plt.subplot(133)
plt.imshow(cv2.cvtColor(dst, cv2.COLOR_BGR2RGB))
plt.title("影像修復結果")
plt.axis("off")

show()

print("------------------------------------------------------------")  # 60個
# cv2.inpaint 影像修復 SP
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 影像對比與亮度調整
import matplotlib.image as img


# output_image = alpha * imput_image + beta
def modify_contrast_and_brightness(image, alpha=1.0, beta=0.0):
    array_alpha = np.array([alpha])  # 對比度
    array_beta = np.array([beta])  # 亮度
    image = cv2.add(image, array_beta)
    image = cv2.multiply(image, array_alpha)
    image = np.clip(image, 0, 255)
    return image


plt.figure(figsize=(12, 8))

image = cv2.imread(filename1)  # 彩色讀取

plt.subplot(121)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖")

modified_image = modify_contrast_and_brightness(image, 1.5, 10.0)

plt.subplot(122)
plt.imshow(cv2.cvtColor(modified_image, cv2.COLOR_BGR2RGB))
plt.title("影像對比與亮度調整")

plt.suptitle("影像對比與亮度調整")
show()

print("------------------------------------------------------------")  # 60個

plt.figure(figsize=(12, 8))

rgb_filename = "D:/_git/vcs/_4.python/opencv/data/rgb256X300.bmp"
rgb_filename = "D:/_git/vcs/_4.python/opencv/data/rgb512.bmp"

image = cv2.imread(rgb_filename)  # 彩色讀取

plt.subplot(331)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖")

"""same
b=image[:,:,0]
g=image[:,:,1]
r=image[:,:,2]
"""

b, g, r = cv2.split(image)

print(image.shape)
# print(image)

print(b.shape)
# print(b)

print(g.shape)
# print(g)

print(r.shape)
# print(r)

print("顯示 ch2 紅 通道 圖")
plt.subplot(334)
plt.imshow(cv2.cvtColor(r, cv2.COLOR_BGR2RGB))
plt.title("紅 第2通道")

print("顯示 ch1 綠 通道 圖")
plt.subplot(335)
plt.imshow(cv2.cvtColor(g, cv2.COLOR_BGR2RGB))
plt.title("綠 第1通道")

print("顯示 ch0 藍 通道 圖")
plt.subplot(336)
plt.imshow(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
plt.title("藍  第0通道")

print("設定第2通道為0")
image[:, :, 2] = 0
plt.subplot(337)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("設定第2通道為0")

print("再設定第1通道為0")
image[:, :, 1] = 0
plt.subplot(338)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("再設定第1通道為0")

print("再設定第0通道為0")
image[:, :, 0] = 0
plt.subplot(339)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("再設定第0通道為0")

plt.suptitle("將一圖分解成 藍 綠 紅 三通道")
show()

print("------------------------------------------------------------")  # 60個

plt.figure(figsize=(12, 8))

rgb_filename = "D:/_git/vcs/_4.python/opencv/data/rgb256X300.bmp"
rgb_filename = "D:/_git/vcs/_4.python/opencv/data/rgb512.bmp"

image = cv2.imread(rgb_filename)  # 彩色讀取

b, g, r = cv2.split(image)

bgr = cv2.merge([b, g, r])
rgb = cv2.merge([r, g, b])

plt.subplot(231)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖")

plt.subplot(232)
plt.imshow(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))  # 照BGR排列 OK
plt.title("B-G-R OK")

plt.subplot(233)
plt.imshow(cv2.cvtColor(rgb, cv2.COLOR_BGR2RGB))  # 照RGB排列 錯相
plt.title("R-G-B NG")

plt.subplot(234)
plt.imshow(cv2.cvtColor(r, cv2.COLOR_BGR2RGB))
plt.title("R分量")

plt.subplot(235)
plt.imshow(cv2.cvtColor(g, cv2.COLOR_BGR2RGB))
plt.title("G分量")

plt.subplot(236)
plt.imshow(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
plt.title("B分量")

plt.suptitle("將一圖分解成 藍 綠 紅 三通道")
show()

print("------------------------------------------------------------")  # 60個

girl_filename = "images/girl.bmp"

image = cv2.imread(girl_filename)  # 彩色讀取

imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(12, 8))

plt.subplot(121)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
plt.title("原圖BGR OK")

plt.subplot(122)
plt.imshow(cv2.cvtColor(imageRGB, cv2.COLOR_BGR2RGB))
plt.title("原圖RGB NG")

plt.suptitle("顯示結果")
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

plt.figure(figsize=(12, 8))

image = cv2.imread("images/8.bmp")  # 彩色讀取

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 轉灰階

plt.subplot(221)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB), cmap=plt.cm.gray)

plt.subplot(222)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB), cmap=plt.cm.gray_r)

plt.subplot(223)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB), cmap="gray")

plt.subplot(224)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB), cmap="gray_r")

plt.suptitle("灰度圖像顯示演示")
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

girl_filename = "images/girl.bmp"

image = cv2.imread(girl_filename)  # 彩色讀取

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 轉灰階

plt.figure(figsize=(12, 8))
plt.subplot(221)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

plt.subplot(222)
plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), cmap=plt.cm.gray)

plt.subplot(223)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB))

plt.subplot(224)
plt.imshow(cv2.cvtColor(gray, cv2.COLOR_BGR2RGB), cmap=plt.cm.gray)

plt.suptitle("灰度圖像顯示演示")
show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

mask = np.zeros((300, 300, 3), dtype="uint8")  # 建立 300x300 的黑色畫布
cv2.circle(mask, (150, 150), 100, WHITE, -1)  # 在畫布上中心點加入一個半徑 100 的白色圓形
mask = cv2.GaussianBlur(mask, (35, 35), 0)  # 進行高斯模糊

cv2.imshow("image", mask)

cv2.waitKey()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# TBD
mask = np.zeros((300, 300, 3), dtype="uint8")
cv2.circle(mask, (150, 150), 100, WHITE, -1)  # 畫圓
mask = cv2.GaussianBlur(mask, (35, 35), 0)
mask = mask / 255  # 除以 255，計算每個像素的黑白色彩在 255 中所佔的比例

img = cv2.imread(filename1)  # 彩色讀取               # 開啟圖片
bg = np.zeros((300, 300, 3), dtype="uint8")  # 產生一張黑色背景
bg = 255 - bg  # 轉換成白色背景
img = img / 255  # 除以 255，計算每個像素的色彩在 255 中所佔的比例
bg = bg / 255  # 除以 255，計算每個像素的色彩在 255 中所佔的比例

out = bg * (1 - mask) + img * mask  # 根據比例混合
out = (out * 255).astype("uint8")  # 乘以 255 之後轉換成整數

cv2.imshow("image", out)

cv2.waitKey()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("製作毛玻璃效果")

img = cv2.imread(filename2)  # 彩色讀取

result = img.copy()
H, W = result.shape[:2]
print(H, W)

for y in range(H - 5):
    for x in range(W - 5):
        random_num = np.random.randint(0, 5)
        result[y, x] = img[y + random_num, x + random_num]

cv2.imshow("src", img)
cv2.imshow("result", result)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def salt_pepper_noise(image, fraction, salt_vs_pepper):
    img = np.copy(image)
    size = img.size
    num_salt = np.ceil(fraction * size * salt_vs_pepper).astype("int")
    num_pepper = np.ceil(fraction * size * (1 - salt_vs_pepper)).astype("int")
    row, column = img.shape

    # 隨機的座標點
    x = np.random.randint(0, column - 1, num_pepper)
    y = np.random.randint(0, row - 1, num_pepper)
    img[y, x] = 0  # 撒上胡椒

    # 隨機的座標點
    x = np.random.randint(0, column - 1, num_salt)
    y = np.random.randint(0, row - 1, num_salt)
    img[y, x] = 255  # 撒上鹽
    return img


fraction = 0.1  # 雜訊佔圖的比例
salt_vs_pepper = 0.5  # 鹽與胡椒的比例

tiger_filename = "D:/_git/vcs/_4.python/_data/tiger.jpg"

image = cv2.imread(tiger_filename, cv2.IMREAD_GRAYSCALE)  # 灰階讀取

noisy = salt_pepper_noise(image, fraction, salt_vs_pepper)

plt.imshow(cv2.cvtColor(noisy, cv2.COLOR_BGR2RGB))
plt.title("胡椒(黑)鹽(白)效果")

show()

# 黑點就好比胡椒，白點就像是鹽，這種加上雜訊的方式，就稱為椒鹽雜訊（Salt & Pepper Noise）

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


def saltpepper(image, n):
    m = int((image.shape[0] * image.shape[1]) * n)
    for a in range(m):
        i = int(np.random.random() * image.shape[1])
        j = int(np.random.random() * image.shape[0])
        if image.ndim == 2:
            image[j, i] = 255
        elif image.ndim == 3:
            image[j, i, 0] = 255
            image[j, i, 1] = 255
            image[j, i, 2] = 255
    for b in range(m):
        i = int(np.random.random() * image.shape[1])
        j = int(np.random.random() * image.shape[0])
        if image.ndim == 2:
            image[j, i] = 0
        elif image.ndim == 3:
            image[j, i, 0] = 0
            image[j, i, 1] = 0
            image[j, i, 2] = 0
    return image


# 上面就是椒鹽噪聲函數，下面是使用方法，大家可以愉快的玩耍了

image0 = cv2.imread(filename_lena_gray)  # 彩色讀取
image = cv2.imread(filename_lena_gray)  # 彩色讀取

print("saltpepper(胡椒鹽)效果")
saltImage = saltpepper(image, 0.02)

plt.figure(figsize=(12, 8))

plt.subplot(121)
plt.imshow(cv2.cvtColor(image0, cv2.COLOR_BGR2RGB))
plt.title("原圖")

plt.subplot(122)
plt.imshow(cv2.cvtColor(saltImage, cv2.COLOR_BGR2RGB))
plt.title("saltpepper(胡椒鹽)效果")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("圖像平滑 salt")


# 模擬椒鹽噪聲，number 指添加椒鹽噪聲的數量
def salt(image, number):
    # 圖像的寬高
    rows, cols = image.shape
    # 加入椒鹽噪聲後的圖像
    saltImage = np.copy(image)
    for i in range(number):
        randR = random.randint(0, rows - 1)
        randC = random.randint(0, cols - 1)
        saltImage[randR][randC] = 0
    return saltImage


tiger_filename = "D:/_git/vcs/_4.python/_data/tiger.jpg"

image = cv2.imread(tiger_filename, cv2.IMREAD_GRAYSCALE)  # 灰階讀取

cv2.imshow("image", image)

# 添加椒鹽噪聲
saltImage = salt(image, 2000)
cv2.imshow("saltImage", saltImage)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# cv2 製作圖像影片檔案

W, H = 180, 180


def make_image(offset, dtype="uint8"):
    W, H = 180, 180
    cx, cy = W // 2, H // 2
    image = np.zeros((H, W, 3), np.uint8)
    for i in range(90 + 30):
        # print(i, end=" ")
        # c = np.sin(((i+offset)%180)*np.pi/180)*256
        c = int(np.sin(((i + offset) % 180) * np.pi / 180) * 256)
        cv2.circle(image, (cx, cy), i, (c, c, c), 1)  # 畫圓
    return image


def make_image(r, dtype="uint8"):
    image = np.zeros((H, W, 3), np.uint8)
    cx, cy = W // 2, H // 2
    cv2.circle(image, (cx, cy), r, RED, 1)  # 畫圓
    return image


def test_avi_output(video_filename, fourcc):
    # fourcc = cv2.FOURCC(*fourcc)
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    vw = cv2.VideoWriter(video_filename, fourcc, 15, (W, H), True)
    if not vw.isOpened():
        return
    for r in range(0, 2000, 1):
        img = make_image(r)
        vw.write(img)
    vw.release()


test_avi_output("tmp_fmp4.avi", "fmp4")
# test_avi_output("tmp_x264.avi", "x264")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename_lena_color = "D:/_git/vcs/_4.python/opencv/data/lena_color.jpg"

image = cv2.imread(filename_lena_color)  # 讀取本機圖片
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # 灰階

_, image = cv2.threshold(image, 120, 255, cv2.THRESH_BINARY_INV)  # 轉為反相黑白

plt.imshow(image, cmap="binary")  # 顯示黑白圖片

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

print("螢幕錄製")

RECORD_SECONDS = 30  # 录制时间

import pyautogui

# 获取屏幕分辨率
screen_size = (1920, 1080)

# 创建视频编码器
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("screen_record.avi", fourcc, 20.0, screen_size)

# 开始录制
start_time = time.time()  # 记录开始时间
while (time.time() - start_time) < RECORD_SECONDS:
    # while True:
    # 获取屏幕截图
    img = pyautogui.screenshot()
    frame = np.array(img)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # 写入视频
    out.write(frame)

# 释放资源
out.release()
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" fail
import pyautogui
import numpy as np
import sounddevice as sd
import wave

# 設定螢幕解析度（根據需要調整）
W, H = pyautogui.size()

# 設定輸出影片檔名
record_filename = (
    "tmp_screen_recording2_" + time.strftime("%Y%m%d_%H%M%S", time.localtime()) + ".mp4"
)

# 設定音訊錄製參數
SAMPLE_RATE = 44100 #取樣率
RECORD_TIME_SECOND = 10  # 錄製時間（秒）

# 初始化audio_buffer
audio_buffer = []#音訊緩衝區

# 開始音訊錄製
def 音訊回呼(indata, frames, time, status):
    if status:
        print("錄製音訊時發生錯誤:", status)
    audio_buffer.extend(indata)

with sd.InputStream(callback=音訊回呼, channels=2, samplerate=SAMPLE_RATE):
    # 初始化影片寫入器 out
    fourcc = cv2.VideoWriter_fourcc(*"XVID")
    out = cv2.VideoWriter(record_filename, fourcc, 20.0, (W, H))

    # 錄製螢幕並儲存到影片
    while True:
        screen_picture = pyautogui.screenshot() #螢幕截圖
        frame = np.array(screen_picture)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        out.write(frame)

        # 錄製指定時間後中斷迴圈
        if len(audio_buffer) >= SAMPLE_RATE * RECORD_TIME_SECOND:
            break

# 將音訊嵌入到影片中
audio_buffer = np.array(audio_buffer)
audio_buffer = np.int16(audio_buffer * 32767)
audio_buffer = audio_buffer.tobytes()
out.write(audio_buffer)

print(f"螢幕錄影已儲存為 {record_filename}")
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

""" TBD
#录制的音频与视频合成为带声音的视频
#录制200帧，带音频的MP4视频，单线程

import pyaudio
import wave
from pyaudio import PyAudio,paInt16
from PIL import ImageGrab
import numpy as np
from moviepy.editor import *
from moviepy.audio.fx import all

CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100
WAVE_OUTPUT_FILENAME = "output.wav"

p = pyaudio.PyAudio()
wf = wave.open(WAVE_OUTPUT_FILENAME, "wb")
wf.setnchannels(CHANNELS)
wf.setsampwidth(p.get_sample_size(FORMAT))
wf.setframerate(RATE)
audio_record_flag = True
def callback(in_data, frame_count, time_info, status):
    wf.writeframes(in_data)
    if audio_record_flag:
        return (in_data, pyaudio.paContinue)
    else:
        return (in_data, pyaudio.paComplete)
stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
                channels=wf.getnchannels(),
                rate=wf.getframerate(),
                input=True,
                stream_callback=callback)
image = ImageGrab.grab()#获得当前屏幕
width = image.size[0]
height = image.size[1]
print("width:", width, "height:", height)
print("image mode:",image.mode)
k=np.zeros((width,height),np.uint8)

fourcc = cv2.VideoWriter_fourcc(*"XVID")#编码格式
video = cv2.VideoWriter("tmp_test.mp4", fourcc, 9.5, (width, height))
#经实际测试，单线程下最高帧率为10帧/秒，且会变动，因此选择9.5帧/秒
#若设置帧率与实际帧率不一致，会导致视频时间与音频时间不一致

print("video recording!!!!!")
stream.start_stream()
print("audio recording!!!!!")
record_count = 0
while True:
    img_rgb = ImageGrab.grab()
    img_bgr=cv2.cvtColor(np.array(img_rgb), cv2.COLOR_RGB2BGR)#转为opencv的BGR格式
    video.write(img_bgr)
    record_count += 1
    if(record_count > 200):
        break
    print(record_count, time.time())

audio_record_flag = False
while stream.is_active():
    time.sleep(1)

stream.stop_stream()
stream.close()
wf.close()
p.terminate()
print("audio recording done!!!!!")

video.release()
cv2.destroyAllWindows()
print("video recording done!!!!!")
"""

""" 影音合併有問題
print("video audio merge!!!!!")
audioclip = AudioFileClip("output.wav")
videoclip = VideoFileClip("test.mp4")
videoclip2 = videoclip.set_audio(audioclip)
video = CompositeVideoClip([videoclip2])
video.write_videofile("test2.mp4",codec="mpeg4")
"""

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個


import math

W = 512
H = 512
cx, cy = W // 2, H // 2

WIDTH = 512
HEIGHT = 512
I = np.zeros((HEIGHT, WIDTH, 3), dtype=np.uint8)

response = 2
red = (0, 0, 255)
green = (0, 255, 0)
blue = (255, 0, 0)
for i in range(H):
    for j in range(W):
        distance = math.sqrt((i - cx) ** 2 + (j - cy) ** 2)
        # sampleMat = np.matrix([[j,i]], dtype=np.float32)
        # response = svm.predict(sampleMat)[1]

        if distance < 100:
            I[i, j] = red
        elif distance < 200:
            I[i, j] = green
        else:
            I[i, j] = blue
## [show]

cv.imshow("image", I)
cv.waitKey()

"""
#cv.circle(I, (px, py), 3, (0, 255, 0), thick)  wrong
#cv.circle(I, (px, py), 3, (255, 0, 0), thick)  wrong
cv.circle(I, (sv[i,0], sv[i,1]), 6, (128, 128, 128), thick)
"""
print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

filename = "data/captcha.jpg"

# 以灰度模式读取图片
gray = cv2.imread(filename, 0)

cv2.imshow("image0", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()

# 将图片的边缘变为白色
height, width = gray.shape
for i in range(width):
    gray[0, i] = 255
    gray[height - 1, i] = 255
for j in range(height):
    gray[j, 0] = 255
    gray[j, width - 1] = 255
# 中值滤波
blur = cv2.medianBlur(gray, 3)  # 模板大小3*3
# 二值化
ret, thresh1 = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY)
contours, hierarchy = cv2.findContours(thresh1, 2, 2)
for cnt in contours:
    # 最小的外接矩形
    x, y, w, h = cv2.boundingRect(cnt)
    if x != 0 and y != 0 and w * h >= 100:
        print((x, y, w, h))


cv2.imshow("image0", thresh1)

cv2.waitKey(0)
cv2.destroyAllWindows()

print("------------------------------------------------------------")  # 60個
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

# 新進 與 測試

# image = image[:, int((w-h)/2):int((h+(w-h)/2))]   # 將影像變成正方形

print("------------------------------------------------------------")  # 60個

image = cv2.imread(filenamexxx, cv2.IMREAD_GRAYSCALE)  # 灰階讀取

cvshow("image", image)

"""
去瑕疵-inpaint
()可以从图像上去除指定区域中的物体，可以用于去除图像上的水印、划痕、 污渍等瑕疵。
它的调用参数如下：
inpaint(src, inpaintMask, inpaintRadius, flags[, dst])
inpainlMask参数是大小和src相同的单通道8位图像，其中不 为0的像素表示需要去除的区域。
inpaintRange参数是处理半径， 半径越大处理时间越长，结果越平滑。
flags参数选择inpaint的算法，目前有两个候选算法： INPAINT_NS 和 INPIANT_TELEA。
用鼠标绘制需要去瑕疵的区域:
"""


def putText(x, y, text, color=(0, 0, 0)):
    global image
    # font_filename = "NotoSansTC-Regular.otf"
    font = ImageFont.truetype(font_filename, 20)
    imagePil = Image.fromarray(image)
    draw = ImageDraw.Draw(imagePil)
    draw.text((x, y), text, fill=color, font=font)
    image = np.array(imagePil)


cv2.rectangle(image, (box[0], box[1]), (box[2], box[3]), RED, 5)  # 繪製外框
putText(box[0], box[3], text, color=RED)  # 放入文字

cv2.circle(
    I, (int(circles[i][2]), int(circles[i][1])), int(circles[i][0]), (255), 2
)  # 畫圓

# 取出圖片的一塊
face = img[70:220, 90:240]  # ROI, 先高後寬
cv2.imshow("Face", face)

src = cv2.imread(filename2, cv2.IMREAD_GRAYSCALE)  # 灰階讀取
src = cv2.imread(filename2)  # 彩色讀取

cv2.waitKey(3000)  # 等待3秒
cv2.destroyWindow("Peony1")  # 刪除Peony1

cv2.waitKey(8000)  # 等待8秒
cv2.destroyAllWindows()

# ------------------------------------------------------------

img = cv2.imread(filename1, cv2.IMREAD_GRAYSCALE)  # 灰階讀取
img = cv2.imread(filename1)  # 彩色讀取

# 影像的屬性
print(f"shape = {img.shape}")
print(f"size  = {img.size}")
print(f"dtype = {img.dtype}")

# ------------------------------------------------------------

# 陣列垂直合併 vstack()
# 陣列水平合併 hstack()

# ------------------------------------------------------------

# 建立GRAY影像陣列
image = np.zeros((5, 12), np.uint8)
print(f"修改前 image=\n{image}")  # 顯示修改前GRAY影像
print(f"image[1,4] = {image[1, 4]}")  # 列出特定像素點的內容

image[1, 4] = 255  # 修改像素點的內容
print(f"修改後 image=\n{image}")  # 顯示修改後的GRAY影像
print(f"image[1,4] = {image[1, 4]}")  # 列出特定像素點的內容

# ------------------------------------------------------------

"""
仿射轉換（Affine transformation），又稱仿射映射，
是指在幾何中，對一個向量空間進行一次線性轉換並接上一個平移，轉換為另一個向量空間。
"""
# ------------------------------------------------------------

result = cv2.calcHist([img_hsv], [0, 1], None, [40, 40], [0, 256, 0, 256])
print(result)
result /= np.max(result) / 255
print(result)
print(result.shape)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

meanBlurImage = np.round(meanBlurImage)

image_0_1 = image / 255.0

# 將灰度值歸一化
image = image / 255.0

# 將圖像歸一化
image_0_1 = image / 255.0
# 將圖像歸一化
image_0_1 = I / 255.0
p = p / 255.0
# 顯示原圖
cvshow("image", image)

# 導向濾波
result = guidedFilter(image_0_1, image_0_1, (17, 17), pow(0.2, 2.0))
cvshow("guidedFilter", result)

# 保存導向濾波的結果
result = result * 255
result[result > 255] = 255
result = np.round(result)
result = result.astype(np.uint8)

# 二值化邊緣，對 imageDoG 閾值處理
edge = np.copy(imageDoG)
edge[edge > 0] = 255
edge[edge <= 0] = 0
edge = edge.astype(np.uint8)

# 保存導向濾波的結果
result = result * 255
result[result > 255] = 255
result = np.round(result)
result = result.astype(np.uint8)

# 縮小圖像
small_I = cv2.resize(
    I,
    dsize=(int(round(s * cols)), int(round(s * rows))),
    interpolation=cv2.INTER_CUBIC,
)
small_p = cv2.resize(
    p,
    dsize=(int(round(s * cols)), int(round(s * rows))),
    interpolation=cv2.INTER_CUBIC,
)

# 放大 small_a 和 small_b
mean_a = cv2.resize(mean_small_a, dsize=(cols, rows), interpolation=cv2.INTER_LINEAR)
mean_b = cv2.resize(mean_small_b, dsize=(cols, rows), interpolation=cv2.INTER_LINEAR)

result = 255 - result

read
img = cv2.imread("car.jpg")  # 彩色讀取

resize
img_small = cv2.resize(img, (300, 100))  # 改變尺寸

# ------------------------------------------------------------

# cv2.namedWindow("Video Player", 0) # 設定視窗名稱
# cv2.resizeWindow("Video Player", 300, 200) # 重設定視窗大小

image = cv2.resize(image, (640 // 2, 480 // 2))

# ------------------------------------------------------------

image = cv2.imread(filename2)  # 彩色讀取  # 預設為彩色 1號
image = cv2.imread(filename2, cv2.IMREAD_GRAYSCALE)  # 灰階讀取

print(image.shape)  # 得到 shape
print(image.dtype)  # uint8

image1 = cv2.imread(filenamexx, cv2.IMREAD_UNCHANGED)  # 彩色讀取
image2 = cv2.imread("test.png", cv2.IMREAD_UNCHANGED)  # 彩色讀取

print(image1.shape)  # (400, 300, 3)  JPG 只有三個色版 BGR
print(image2.shape)  # (400, 300, 4)  PNG 四個色版 GRA

image = cv2.imread(filenamexx, cv2.IMREAD_UNCHANGED)  # 彩色讀取
image = cv2.cvtColor(image, cv2.COLOR_BGR2BGRA)  # 轉換成 BGRA 色彩模式

print(image.shape)  # (400, 300, 4)  第三個數值變成 4

# 轉換為 8 位圖，保存結果
imageAbstraction = 255 * imageAbstraction
imageAbstraction = np.round(imageAbstraction)
imageAbstraction = imageAbstraction.astype(np.uint8)

# 組數
numberBins = 256
histogram, bins, patch_image = plt.hist(
    histSeq, numberBins, facecolor="black", histtype="bar"
)

# 組數
numberBins = 256
histogram, bins, patch_image = plt.hist(
    histNormResultSeq, numberBins, facecolor="black", histtype="bar"
)

# 組數
numberBins = 256
histogram, bins, patch_image = plt.hist(
    histEqualResultSeq, numberBins, facecolor="black", histtype="bar"
)

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

from os import path

fsize = path.getsize(filename)
print("size = {:07d} bytes".format(fsize))

# 將同一張圖片存成不同品質圖片

filename3 = "D:/_git/vcs/_4.python/opencv/data/lena_color.jpg"

img = cv2.imread(filename3)  # 彩色讀取

for quality in [90, 60, 30]:
    cv2.imwrite(
        "tmp_lena_q{:02d}.jpg".format(quality), img, [cv2.IMWRITE_JPEG_QUALITY, quality]
    )


x1, y1 = 100, 100
x2, y2 = 300, 200
x3, y3 = 200, 300
x4, y4 = 50, 250
cnt = np.array([[x1, y1], [x2, y2], [x3, y3], [x4, y4]])  # 必须是array数组的形式
print(cnt)
print(type(cnt))

r = 10
cv2.circle(img, (x1, y1), r, BLUE, -1)  # 畫圓
cv2.circle(img, (x2, y2), r, BLUE, -1)  # 畫圓
cv2.circle(img, (x3, y3), r, BLUE, -1)  # 畫圓
cv2.circle(img, (x4, y4), r, BLUE, -1)  # 畫圓

plt.subplots_adjust(0.02, 0, 0.98, 1, 0.02, 0)

win_name = "mypicture"  # 窗口名称
# cv2.WINDOW_NORMAL:可以手动调整窗口大小
cv2.namedWindow(win_name, cv2.WINDOW_NORMAL)

img = cv2.imread(filenamexx, 0)  # 0 黑白图片；1 原色图片

cv2.imshow(win_name, img)  # 显示图片

cv2.waitKey(0)
cv2.destroyAllWindows()  # 销毁创建的对象

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# no file
# 02opencvmatplotlib.py

# 读取图片
img = cv2.imread("tmp_picture1.mono.pgm", 0)  # 黑白图片

plt.imshow(img, cmap="gray", interpolation="bicubic")
plt.xticks([]), plt.yticks([])  # 隐藏 X Y 坐标

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 零碎的code

print("圖片調整成相同大小(單層)", srcDir, "=>", dstDir)
img_car = cv2.imread(car, cv2.IMREAD_COLOR)  # 彩色讀取      # 讀車子影像
img_car_resize = cv2.resize(img_car, (width, height))

print("------------------------------------------------------------")  # 60個

car_img = cv2.imread(car, cv2.IMREAD_COLOR)  # 彩色讀取  # 讀車子影像
outname = carname[1].replace(".jpg", ".bmp")  # 將jpg改為bmp
cv2.imwrite(fullpath, car_img)  # 寫入資料夾
print("在 bmpCar 資料夾重新命名車輛副檔名成功")

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

width = 500  # 負樣本寬
height = 400  # 負樣本高
img = cv2.imread(car, cv2.IMREAD_GRAYSCALE)  # 灰階讀取 車子影像
img_resize = cv2.resize(img, (width, height))  # 調整負樣本影像
imgname = "notcar" + str(index)


plt.Circle((tx, ty), r, fill=None, alpha=0.5, lw=2, ls="dashed")
# plt.add_artist(circle)
plt.Circle((sx, sy), r, fill=None, alpha=0.5, lw=2, color="black")
# plt.add_artist(circle)

fig, ax = plt.subplots(1, 1, figsize=(8, 8))
fig.subplots_adjust(0, 0, 1, 1, 0, 0)

ax.imshow(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))  # 先轉換成RGB再顯示
circle = plt.Circle((tx, ty), r, fill=None, alpha=0.5, lw=2, ls="dashed")
ax.add_artist(circle)
circle = plt.Circle((sx, sy), r, fill=None, alpha=0.5, lw=2, color="black")
ax.add_artist(circle)
ax.axis("off")

show()

print("------------------------------------------------------------")  # 60個
print("------------------------------------------------------------")  # 60個

# 使用matplotlib.collections顯示大量曲線
from matplotlib import collections as mc

fig, ax = plt.subplots(figsize=(8, 8))
ax.set_aspect("equal")
polys = mc.PolyCollection(lines, array=np.array(levels), facecolors="none")
ax.add_collection(polys)
ax.set_xlim(0, image.shape[1])
ax.set_ylim(image.shape[0], 0)
ax.title("aaaaaaaaaaa")

show()




# raise 的用法

if img is None:
    raise FileNotFoundError(filename)

if img is None:
    raise FileNotFoundError(filename)

if img is None:
    raise FileNotFoundError(filename)

