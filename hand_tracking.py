
import cv2
import mediapipe as mp
import time


class handDetector:
    def __init__(
        self,
        mode=False,
        maxHands=2,
        detectionCon=0.5,
        trackCon=0.5
    ):
        self.mode = mode
        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands

        self.hands = self.mpHands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.maxHands,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )

        self.mpDraw = mp.solutions.drawing_utils
        self.results = None

    def findHands(self, img, draw=True):
        if img is None:
            return None

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                if draw:
                    self.mpDraw.draw_landmarks(
                        img,
                        handLms,
                        self.mpHands.HAND_CONNECTIONS
                    )

        return img

    def findPosition(
        self,
        img,
        handNo=0,
        draw=True,
        color=(255, 0, 255),
        z_axis=False
    ):
        lmList = []

        if img is None or self.results is None:
            return lmList

        hands = self.results.multi_hand_landmarks

        if not hands or handNo < 0 or handNo >= len(hands):
            return lmList

        myHand = hands[handNo]
        h, w, _ = img.shape

        for id, lm in enumerate(myHand.landmark):
            cx = int(lm.x * w)
            cy = int(lm.y * h)

            if z_axis:
                cz = round(lm.z, 3)
                lmList.append([id, cx, cy, cz])
            else:
                lmList.append([id, cx, cy])

            if draw:
                cv2.circle(
                    img,
                    (cx, cy),
                    5,
                    color,
                    cv2.FILLED
                )

        return lmList
    def getHandedness(self, handNo=0):
        if self.results is None or not self.results.multi_handedness:
            return None

        if handNo >= len(self.results.multi_handedness):
            return None

        return self.results.multi_handedness[
            handNo
        ].classification[0].label

    def close(self):
        self.hands.close()


def main():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Webcam tidak dapat dibuka.")
        return

    detector = handDetector(maxHands=1)

    pTime = 0

    try:
        while True:
            success, img = cap.read()

            if not success:
                print("Error: Gagal membaca frame kamera.")
                break
            img = cv2.flip(img, 1)

            img = detector.findHands(img)
            lmList = detector.findPosition(
                img,
                z_axis=True,
                draw=False
            )

            if lmList:
                print(lmList[4])

            cTime = time.time()
            fps = 1 / (cTime - pTime) if pTime else 0
            pTime = cTime

            cv2.putText(
                img,
                f"FPS: {int(fps)}",
                (10, 70),
                cv2.FONT_HERSHEY_PLAIN,
                3,
                (255, 0, 255),
                3
            )

            cv2.imshow("Hand Tracking", img)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        detector.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
