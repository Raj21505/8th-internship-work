import cv2
import numpy as nx_pydot
import os

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "Coins.jpg")
# load image
img = cv2.imread(image_path)

# gray image
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# blur using gussian blur
blur = cv2.GaussianBlur(gray, (9,9), 0)

# edge detection using canny
edges = cv2.Canny(blur, 85, 170)

save_path = os.path.join(current_dir, "Coins-Border.jpg")
cv2.imwrite(save_path, edges)

cv2.imshow("Edges", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()

# coutours
countours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

cnt = 0
for c in countours:
    cnt += 1

print(cnt)
