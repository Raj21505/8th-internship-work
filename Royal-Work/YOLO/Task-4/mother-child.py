from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model("holding2.webp")
# results = model("holding1.jpg")
# results = model("holding.jpg")
# results = model("man.jpg")

names = model.names

person_count = 0

for r in results:
    for box in r.boxes:
        if names[int(box.cls)] == "person":
            person_count += 1

if person_count >= 2:
    print("Mother is holding her child")
else:
    print("No mother holding child detected")
