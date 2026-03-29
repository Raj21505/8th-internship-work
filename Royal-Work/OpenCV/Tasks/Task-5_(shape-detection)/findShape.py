import cv2
import numpy as np
import os

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "Shapes.jpg")

img = cv2.imread(image_path)

if img is None:
    print("Image not found!")
    exit()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Adaptive threshold (better than simple threshold)
thresh = cv2.adaptiveThreshold(
    gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2
)

contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for c in contours:
    area = cv2.contourArea(c)

    if area > 500:
        perimeter = cv2.arcLength(c, True)

        # Slightly increase epsilon
        approx = cv2.approxPolyDP(c, 0.03 * perimeter, True)

        corners = len(approx)

        x, y, w, h = cv2.boundingRect(approx)

        shape = "Not Known"

        if corners == 3:
            shape = "Triangle"

        elif corners == 4:
            aspect_ratio = w / float(h)
            if 0.90 <= aspect_ratio <= 1.10:
                shape = "Square"
            else:
                shape = "Rectangle"

        elif corners == 5:
            shape = "Pentagon"

        elif corners == 6:
            shape = "Hexagon"

        elif corners > 6:
            shape = "Circle"

        cv2.putText(img, shape, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

cv2.imshow("Shapes", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
