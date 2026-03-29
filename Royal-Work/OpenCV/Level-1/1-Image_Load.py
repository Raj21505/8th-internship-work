import cv2

img = cv2.imread("D:\Internship\RoyalTechnosoft\Work\Royal-Work\OpenCV\Cooker.jpg")
cv2.imshow("Image",img)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(type(img))
print(img.shape)  
# (116, 186, 3)
# (height , width , channel)

# Blue Channel
blue = img[:,:,0]
cv2.imshow("Blue",blue)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Red Channel
red = img[:, :, 2]
cv2.imshow("Red", red)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Green Channel
green = img[:, :, 1]
cv2.imshow("Green", green)
cv2.waitKey(0)
cv2.destroyAllWindows()

h,w = green.shape
print(h,w)
