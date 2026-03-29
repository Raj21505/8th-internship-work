from ultralytics import YOLO
import os

model = YOLO("yolov8n.pt")

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "cars.webp")
# image_path = os.path.join(current_dir, "objects.webp")

results = model(image_path, show=True, save=True)

boxes = results[0].boxes
bus_found = False

for box in boxes:
    class_id = int(box.cls)
    obj_name = model.names[class_id]

    if obj_name == "bus":
        bus_found = True
        break

if bus_found:
    print("\nThere is a bus in the image")
else:
    print("\nThere is no bus in the image")
