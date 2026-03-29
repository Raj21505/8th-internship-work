import cv2
import numpy as np
import os

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "traffic-2.jpg")

image = cv2.imread(image_path)

if image is None:
    print("File not found")
    exit()

height, width = image.shape[:2]

# Convert to HSV color space
hsv_img = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Define red color limits
red_low_1 = np.array([0, 160, 160])
red_high_1 = np.array([12, 255, 255])

red_low_2 = np.array([168, 160, 160])
red_high_2 = np.array([180, 255, 255])

mask_a = cv2.inRange(hsv_img, red_low_1, red_high_1)
mask_b = cv2.inRange(hsv_img, red_low_2, red_high_2)

# Combine masks differently
final_mask = cv2.bitwise_or(mask_a, mask_b)

# Smooth mask
final_mask = cv2.GaussianBlur(final_mask, (9, 9), 0)

# Detect contours
objects, _ = cv2.findContours(final_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for obj in objects:

    obj_area = cv2.contourArea(obj)

    if 400 < obj_area < 2500:

        perimeter = cv2.arcLength(obj, True)

        if perimeter > 0:

            circle_ratio = (4 * np.pi * obj_area) / (perimeter**2)

            if circle_ratio >= 0.80:

                x, y, w, h = cv2.boundingRect(obj)

                center_x = x + w // 2
                center_y = y + h // 2

                approx_radius = int(max(w, h) / 2)

                # Restrict detection zone
                if center_y < int(height * 0.65):

                    # Bright region check
                    if hsv_img[center_y, center_x][2] > 190:

                        cv2.circle(
                            image, (center_x, center_y), approx_radius, (0, 255, 0), 3
                        )

                        cv2.putText(
                            image,
                            "Found",
                            (center_x - 45, center_y - approx_radius - 8),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            (0, 0, 255),
                            2,
                        )

cv2.imshow("Traffic Light Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
