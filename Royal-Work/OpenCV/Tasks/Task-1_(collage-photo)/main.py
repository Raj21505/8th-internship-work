import cv2
import numpy as np
import os

# -------------------------
# 1. Read Image
# -------------------------

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "car.png")

img = cv2.imread(image_path)
img = cv2.resize(img, (250,200))
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# -------------------------
# 2. Image Transformations (Different Angles)
# -------------------------

# Rotation
(h, w) = img.shape[:2]
center = (w // 2, h // 2)

M1 = cv2.getRotationMatrix2D(center, 15, 1.0)
M2 = cv2.getRotationMatrix2D(center, -15, 1.0)

rotate1 = cv2.warpAffine(img, M1, (w, h))
rotate2 = cv2.warpAffine(img, M2, (w, h))

# Flip
flip1 = cv2.flip(img, 1)
flip2 = cv2.flip(img, 0)

# Perspective (simple zoom)
zoom = cv2.resize(img, None, fx=1.2, fy=1.2)
zoom = zoom[0:h, 0:w]

# Blur
blur = cv2.GaussianBlur(img, (11,11), 0)

# -------------------------
# 3. Color Detection (Red, Green, Blue)
# -------------------------

# RED (2 ranges)
lower_red1 = np.array([0,120,70])
upper_red1 = np.array([10,255,255])
lower_red2 = np.array([170,120,70])
upper_red2 = np.array([180,255,255])

mask_red = cv2.inRange(hsv, lower_red1, upper_red1) + \
           cv2.inRange(hsv, lower_red2, upper_red2)

# GREEN
lower_green = np.array([35,100,100])
upper_green = np.array([85,255,255])
mask_green = cv2.inRange(hsv, lower_green, upper_green)

# BLUE
lower_blue = np.array([100,150,0])
upper_blue = np.array([140,255,255])
mask_blue = cv2.inRange(hsv, lower_blue, upper_blue)

# Apply masks
result_red = cv2.bitwise_and(img, img, mask=mask_red)
result_green = cv2.bitwise_and(img, img, mask=mask_green)
result_blue = cv2.bitwise_and(img, img, mask=mask_blue)

# Pixel count
red_pixels = cv2.countNonZero(mask_red)
green_pixels = cv2.countNonZero(mask_green)
blue_pixels = cv2.countNonZero(mask_blue)

print("Red Pixels:", red_pixels)
print("Green Pixels:", green_pixels)
print("Blue Pixels:", blue_pixels)

# -------------------------
# 4. Headlight Detection
# -------------------------

# gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# gray = cv2.medianBlur(gray, 5)

# circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT,
#                            dp=1,
#                            minDist=50,
#                            param1=50,
#                            param2=30,
#                            minRadius=10,
#                            maxRadius=80)

# headlight_img = img.copy()

# if circles is not None:
#     circles = np.uint16(np.around(circles))
#     for i in circles[0, :]:
#         cv2.circle(headlight_img, (i[0], i[1]), i[2], (0,255,255), 3)
#         cv2.circle(headlight_img, (i[0], i[1]), 2, (0,0,255), 3)

# -------------------------
# 5. Show All Outputs
# -------------------------

# cv2.imshow("Original", img)
# cv2.imshow("Rotate +15", rotate1)
# cv2.imshow("Rotate -15", rotate2)
# cv2.imshow("Flip Horizontal", flip1)
# cv2.imshow("Flip Vertical", flip2)
# cv2.imshow("Zoom", zoom)
# cv2.imshow("Blur", blur)

# cv2.imshow("Red Detection", result_red)
# cv2.imshow("Green Detection", result_green)
# cv2.imshow("Blue Detection", result_blue)

# cv2.imshow("Headlight Detection", headlight_img)

row_1 = np.hstack((img,rotate1,flip1,zoom,result_red))
row_2 = np.hstack((blur,rotate2,flip2,result_green,result_blue))

collage = np.vstack((row_1,row_2))

cv2.imshow("Collage",collage)
cv2.waitKey(0)
cv2.destroyAllWindows()
