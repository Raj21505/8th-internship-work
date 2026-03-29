# --------------------------------#
# Only OpenCV #
# --------------------------------#

import cv2
import os

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "vehicle.jpeg")
xml_path = os.path.join(current_dir, "cars.xml")
# Load image
img = cv2.imread(image_path)

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Load car cascade
car_cascade = cv2.CascadeClassifier(xml_path)

if car_cascade.empty():
    print("Error loading cars.xml file")
    exit()

# Detect vehicles
cars = car_cascade.detectMultiScale(
    gray, scaleFactor=1.1, minNeighbors=3, minSize=(60, 60)
)

# Draw bounding boxes
for x, y, w, h in cars:
    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.putText(
        img, "Vehicle", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2
    )

print("Total Vehicles Detected:", len(cars))

# Show result
cv2.imshow("OpenCV Vehicle Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()


# ----------------------------------#
        # OpenCV + YOLO #
# ----------------------------------#

import cv2
from ultralytics import YOLO
import os

# Load YOLOv8 model (nano version - lightweight)
model = YOLO("yolov8n.pt")

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "vehicle.jpeg")

# Load image
image = cv2.imread(image_path)

# Run detection
results = model(image)

vehicle_count = 0

# COCO vehicle class IDs
vehicle_classes = [2, 3, 5, 7]
# 2=car, 3=motorcycle, 5=bus, 7=truck

for r in results:
    boxes = r.boxes
    for box in boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        if cls in vehicle_classes and conf > 0.4:
            vehicle_count += 1

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Draw rectangle
            cv2.rectangle(image, (x1, y1), (x2, y2), (0, 255, 0), 2)

            # Label text
            label = f"Vehicle {vehicle_count}"
            cv2.putText(
                image,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2,
            )

# Display total count
cv2.putText(
    image,
    f"Total Vehicles: {vehicle_count}",
    (20, 50),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 0, 255),
    3,
)

cv2.imshow("Vehicle Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
