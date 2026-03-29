from ultralytics import YOLO
import cv2
import os

# Load stronger YOLO model
model = YOLO("yolov8m.pt")

# Image path
current_dir = os.path.dirname(__file__)
# image_path = os.path.join(current_dir, "phone-call1.webp")
# image_path = os.path.join(current_dir, "phone-call2.jpg")
# image_path = os.path.join(current_dir, "phone-call3.png")
image_path = os.path.join(current_dir, "phone-call4.jpg")

# Run detection
results = model(image_path, conf=0.25)

# Read image with OpenCV
frame = cv2.imread(image_path)

persons = []
phones = []

boxes = results[0].boxes

# Collect persons and phones
for box in boxes:
    class_id = int(box.cls)
    name = model.names[class_id]

    x1, y1, x2, y2 = map(int, box.xyxy[0])

    if name == "person":
        persons.append((x1, y1, x2, y2))

    if name == "cell phone":
        phones.append((x1, y1, x2, y2))

# Check each person
for px1, py1, px2, py2 in persons:

    speaking = False

    # Define head area (top 40% of person box)
    head_y2 = py1 + int((py2 - py1) * 0.4)

    for phx1, phy1, phx2, phy2 in phones:

        # phone center
        cx = (phx1 + phx2) // 2
        cy = (phy1 + phy2) // 2

        # check if phone is near head
        if px1 < cx < px2 and py1 < cy < head_y2:
            speaking = True
            break

    if speaking:
        color = (0, 0, 255)
        text = "Speaking on Phone"
        print("Person is Speaking on the phone")
    else:
        color = (0, 255, 0)
        text = "Not Speaking"
        print("Person is NOT speaking")

    # Draw person box
    cv2.rectangle(frame, (px1, py1), (px2, py2), color, 2)

    # Draw head region box
    cv2.rectangle(frame, (px1, py1), (px2, head_y2), (255, 255, 0), 1)

    cv2.putText(frame, text, (px1, py1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

# Draw phone boxes
for phx1, phy1, phx2, phy2 in phones:

    cv2.rectangle(frame, (phx1, phy1), (phx2, phy2), (255, 0, 0), 2)

    cv2.putText(
        frame, "Phone", (phx1, phy1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2
    )

# Show result
cv2.imshow("Phone Detection", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()
