import cv2
import numpy as np
import os

# Resize Helper
def resize_image(img, width=500):
    h, w = img.shape[:2]
    ratio = width / w
    return cv2.resize(img, (width, int(h * ratio)))

# Add Filter Name
def add_text(img, text):
    overlay = img.copy()
    cv2.rectangle(
        overlay, (0, img.shape[0] - 40), (img.shape[1], img.shape[0]), (0, 0, 0), -1
    )
    img = cv2.addWeighted(overlay, 0.4, img, 0.6, 0)

    cv2.putText(
        img,
        text,
        (10, img.shape[0] - 12),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2,
        cv2.LINE_AA,
    )
    return img

# Cinematic Filters

# 1. Paris (Bright + soft pink tone)
def paris(img):
    img = cv2.convertScaleAbs(img, alpha=1.15, beta=15)
    b, g, r = cv2.split(img)
    r = cv2.add(r, 25)
    return cv2.merge((b, g, r))


# 2. Simple (Clean + soft smooth)
def simple(img):
    return cv2.bilateralFilter(img, 10, 75, 75)


# 3. Los Angeles (Warm sunset cinematic)
def los_angeles(img):
    img = cv2.convertScaleAbs(img, alpha=1.2, beta=20)
    b, g, r = cv2.split(img)
    r = cv2.add(r, 35)
    g = cv2.add(g, 10)
    return cv2.merge((b, g, r))


# 4. Midnight (Dark + teal shadows)
def midnight(img):
    img = cv2.convertScaleAbs(img, alpha=0.7, beta=-25)
    b, g, r = cv2.split(img)
    b = cv2.add(b, 40)
    return cv2.merge((b, g, r))


# 5. Grainy (Cinematic film grain)
def grainy(img):
    noise = np.random.normal(0, 20, img.shape).astype(np.int16)
    noisy = img.astype(np.int16) + noise
    noisy = np.clip(noisy, 0, 255).astype(np.uint8)
    return noisy


# 6. Handheld (Warm + slight vignette feel)
def handheld(img):
    img = cv2.convertScaleAbs(img, alpha=1.1, beta=10)

    rows, cols = img.shape[:2]
    mask = np.zeros((rows, cols), np.uint8)

    cv2.circle(mask, (cols // 2, rows // 2), int(min(rows, cols) / 1.5), 255, -1)

    blur_mask = cv2.GaussianBlur(mask, (151, 151), 0)
    vignette = cv2.merge([blur_mask] * 3)
    vignette = vignette / 255

    handheld_img = img * vignette
    return handheld_img.astype(np.uint8)

# 7. Graphite (High contrast B&W)
def graphite(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


# 8. Hyper (High saturation + clarity)
def hyper(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    s = cv2.add(s, 60)
    v = cv2.add(v, 15)
    hsv = cv2.merge((h, s, v))
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)


# 9. Soft Light (Glow effect)
def soft_light(img):
    blur = cv2.GaussianBlur(img, (25, 25), 0)
    return cv2.addWeighted(img, 1.3, blur, -0.3, 0)

# Main

current_dir = os.path.dirname(__file__)
image_path = os.path.join(current_dir, "Snorlex.jpg")

img = cv2.imread(image_path)
if img is None:
    print("Image not found")
    exit()

img = resize_image(img)

# Apply filters
images = [
    add_text(img.copy(), "Original"),
    add_text(paris(img.copy()), "Paris"),
    add_text(simple(img.copy()), "Simple"),
    add_text(los_angeles(img.copy()), "Los Angeles"),
    add_text(midnight(img.copy()), "Midnight"),
    add_text(grainy(img.copy()), "Grainy"),
    add_text(handheld(img.copy()), "Handheld"),
    add_text(graphite(img.copy()), "Graphite"),
    add_text(hyper(img.copy()), "Hyper"),
    add_text(soft_light(img.copy()), "Soft Light"),
]

# Resize all equal
images = [resize_image(im, 350) for im in images]

# Fill to make 5 columns grid
while len(images) % 5 != 0:
    images.append(np.zeros_like(images[0]))

# Create 5-column grid
rows = []
for i in range(0, len(images), 5):
    row = np.hstack(images[i : i + 5])
    rows.append(row)

collage = np.vstack(rows)

save_path = os.path.join(current_dir, "collage.jpg")
# Save automatically
cv2.imwrite(save_path, collage)

# Show
cv2.imshow("Instagram Style Filters", collage)
cv2.waitKey(0)
cv2.destroyAllWindows()
