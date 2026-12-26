import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Kamera tidak dapat dibuka")
    exit()

while True:
    success, img = cap.read()

    if not success:
        break
    img = cv2.flip(img, 1)  # Membalikkan gambar secara horizontal
    cv2.imshow("Camera Test", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()