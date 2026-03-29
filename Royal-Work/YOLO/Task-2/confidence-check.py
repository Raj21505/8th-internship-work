from ultralytics import YOLO
import os

model = YOLO("yolov8n.pt")

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "objects.webp")

# results = model("blur.png")
results = model(image_path)

names = model.names

for r in results:
    for box in r.boxes:
        conf = float(box.conf)  # confidence score
        cls = int(box.cls)  # class id
        label = names[cls]

        if conf > 0.80:
            print(f"{label} detected with confidence {conf:.2f}")
        else:
            print("Sorry but not possible to detect objects in your image.")