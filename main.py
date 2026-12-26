import cv2
import time
import math
import numpy as np
import pyautogui
import autopy
import hand_tracking as htm
import config
from pycaw.pycaw import AudioUtilities

last_click_time = 0
last_action_time = 0
last_scroll_time = 0
click_message = ""

def putText(img, mode, loc=(250, 450), color=(0, 255, 255)):
    cv2.putText(
        img,
        str(mode),
        loc,
        cv2.FONT_HERSHEY_COMPLEX_SMALL,
        3,
        color,
        3
    )

def control_volume(img, lmList, fingers, volume):
    if not lmList:
        return

    if fingers[-1] == 1:
        return

    x1, y1 = lmList[4][1], lmList[4][2]
    x2, y2 = lmList[8][1], lmList[8][2]

    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

    color = (0, 215, 255)

    cv2.circle(img, (x1, y1), 10, color, cv2.FILLED)
    cv2.circle(img, (x2, y2), 10, color, cv2.FILLED)
    cv2.line(img, (x1, y1), (x2, y2), color, 3)
    cv2.circle(img, (cx, cy), 8, color, cv2.FILLED)

    length = math.hypot(x2 - x1, y2 - y1)
    length = np.clip(length, 50, 200)

    vol = np.interp(length, [50, 200], [0.0, 1.0])
    vol = float(np.clip(vol, 0.0, 1.0))

    volume.SetMasterVolumeLevelScalar(vol, None)

    volPer = vol * 100
    volBar = np.interp(vol, [0.0, 1.0], [400, 150])

    if length <= 50:
        cv2.circle(img, (cx, cy), 11, (0, 0, 255), cv2.FILLED)

    cv2.rectangle(img, (30, 150), (55, 400), (209, 206, 0), 3)

    cv2.rectangle(
        img,
        (30, int(volBar)),
        (55, 400),
        (215, 255, 127),
        cv2.FILLED
    )

    cv2.putText(
        img,
        f'{int(volPer)}%',
        (25, 430),
        cv2.FONT_HERSHEY_COMPLEX,
        0.9,
        (209, 206, 0),
        3
    )

def control_scroll(img, lmList, fingers):
    global last_scroll_time

    if not lmList:
        return

    current_time = time.time()

    if current_time - last_scroll_time < config.SCROLL_COOLDOWN:
        return

    cv2.rectangle(
        img,
        (200, 410),
        (245, 460),
        (255, 255, 255),
        cv2.FILLED
    )

    if fingers == [0, 1, 0, 0, 0]:
        putText(
            img,
            'U',
            loc=(200, 455),
            color=(0, 255, 0)
        )
        pyautogui.scroll(config.SCROLL_AMOUNT)
        last_scroll_time = current_time

    elif fingers == [0, 1, 1, 0, 0]:
        putText(
            img,
            'D',
            loc=(200, 455),
            color=(0, 0, 255)
        )
        pyautogui.scroll(-config.SCROLL_AMOUNT)
        last_scroll_time = current_time

def control_cursor(img, lmList, fingers):
    if not lmList:
        return

    if fingers[1:] == [0, 0, 0, 0]:
        return

    cv2.rectangle(
        img,
        (110, 20),
        (620, 350),
        (255, 255, 255),
        3
    )

    x1, y1 = lmList[8][1], lmList[8][2]

    screen_width, screen_height = autopy.screen.size()

    x = int(np.interp(x1, [110, 620], [0, screen_width - 1]))
    y = int(np.interp(y1, [20, 350], [0, screen_height - 1]))

    # Keep mouse coordinates within screen boundaries
    x = max(0, min(x, screen_width - 1))
    y = max(0, min(y, screen_height - 1))

    cv2.circle(
        img,
        (lmList[8][1], lmList[8][2]),
        7,
        (255, 255, 255),
        cv2.FILLED
    )

    cv2.circle(
        img,
        (lmList[4][1], lmList[4][2]),
        10,
        (0, 255, 0),
        cv2.FILLED
    )

    # Move mouse cursor
    autopy.mouse.move(x, y)

def right_click(img, lmList, fingers):
    global last_click_time, last_action_time, click_message

    if not lmList:
        return

    current_time = time.time()

    if fingers == [1, 1, 0, 0, 1]:
        if current_time - last_click_time >= config.CLICK_COOLDOWN:
            pyautogui.click(button='right')
            last_click_time = current_time

            last_action_time = current_time
            click_message = "Right Click Successful"

def left_click(img, lmList, fingers):
    global last_click_time, last_action_time, click_message

    if not lmList:
        return

    current_time = time.time()

    if fingers == [0, 1, 0, 0, 1]:
        if current_time - last_click_time >= config.CLICK_COOLDOWN:
            pyautogui.click()
            last_click_time = current_time

            last_action_time = current_time
            click_message = "Left Click Successful"


def double_click(img, lmList, fingers):
    global last_click_time, last_action_time, click_message

    if not lmList:
        return

    current_time = time.time()

    if fingers == [1, 0, 0, 0, 1]:
        if current_time - last_click_time >= config.DOUBLE_CLICK_COOLDOWN:
            pyautogui.doubleClick()
            last_click_time = current_time

            last_action_time = current_time
            click_message = "Double Click Successful"

def select_gesture(lmList, detector, tipIds, mode, active):
    fingers = []

    if not lmList:
        return fingers, 'N', 0

    # Thumb detection
    handedness = detector.getHandedness()

    thumb_tip_x = lmList[4][1]
    thumb_ip_x = lmList[3][1]

    if handedness == "Right":
        fingers.append(1 if thumb_tip_x < thumb_ip_x else 0)

    elif handedness == "Left":
        fingers.append(1 if thumb_tip_x > thumb_ip_x else 0)

    else:
        fingers.append(0)

    # Other fingers detection
    for id in range(1, 5):
        if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    # Gesture selection
    if fingers == [0, 0, 0, 0, 0]:
        return fingers, 'N', 0

    elif active == 0:

        if fingers in ([0, 1, 0, 0, 0], [0, 1, 1, 0, 0]):
            mode = 'Scroll'

        elif fingers == [1, 1, 0, 0, 0]:
            mode = 'Volume'

        elif fingers == [1, 1, 1, 1, 1]:
            mode = 'Cursor'

        elif fingers == [0, 1, 0, 0, 1]:
            mode = 'Right'

        elif fingers == [0, 0, 0, 0, 1]:
            mode = 'Left'

        elif fingers == [1, 0, 0, 0, 1]:
            mode = 'DoubleClick'

        if mode != 'N':
            active = 1

    return fingers, mode, active
def main():

    # Initialize camera
    cap = cv2.VideoCapture(config.CAMERA_INDEX)

    if not cap.isOpened():
        print("Error: Kamera tidak dapat dibuka.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, config.FRAME_HEIGHT)

    # Initialize hand detector
    detector = htm.handDetector(
        maxHands=config.MAX_HANDS,
        detectionCon=config.DETECTION_CONFIDENCE,
        trackCon=config.TRACKING_CONFIDENCE
    )

    # FPS configuration
    pTime = time.time()

    # Audio configuration
    devices = AudioUtilities.GetSpeakers()
    volume = devices.EndpointVolume

    # Gesture configuration
    tipIds = [4, 8, 12, 16, 20]
    mode = 'N'
    active = 0
    try:
        while True:
            success, img = cap.read()
            if not success:
                print("Error: Gagal membaca frame dari kamera.")
                break

            # Flip the image
            img = cv2.flip(img, 1)
            
            img = detector.findHands(img)
            lmList = detector.findPosition(img, draw=False)
            fingers, mode, active = select_gesture(
                lmList,
                detector,
                tipIds,
                mode,
                active
            )                           

            # Execute gestures
            if mode == 'Scroll':
                active = 1
                putText(img, mode)
                control_scroll(img, lmList, fingers)

            elif mode == 'Volume':
                active = 1
                putText(img, mode)
                control_volume(img, lmList, fingers, volume)

                if lmList and fingers[-1] == 1:
                    active = 0
                    mode = 'N'

            elif mode == 'Right':
                active = 1
                putText(img, mode)
                cv2.rectangle(img, (200, 410), (245, 460), (255, 255, 255), cv2.FILLED)
                right_click(img, lmList, fingers)

            elif mode == 'Left':
                active = 1
                putText(img, mode)
                cv2.rectangle(img, (200, 410), (245, 460), (255, 255, 255), cv2.FILLED)
                left_click(img, lmList, fingers)

            elif mode == 'DoubleClick':
                active = 1
                putText(img, mode)
                cv2.rectangle(img, (200, 410), (245, 460), (255, 255, 255), cv2.FILLED)
                double_click(img, lmList, fingers)

            elif mode == 'Cursor':
                active = 1
                putText(img, mode)

                if fingers[1:] == [0, 0, 0, 0]:
                    active = 0
                    mode = 'N'
                else:
                    control_cursor(img, lmList, fingers)
            print(f"Fingers: {fingers} | Mode: {mode} | Active: {active}")

            cTime = time.time()
            fps = 1 / (cTime - pTime) if cTime > pTime else 0
            pTime = cTime

            if click_message and time.time() - last_action_time < config.CLICK_MESSAGE_DURATION:
                cv2.putText(
                    img,
                    click_message,
                    (100, 400),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )
            cv2.imshow('Hand LiveFeed',img)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

    finally:
        cap.release()
        detector.close()
        cv2.destroyAllWindows()
        print("Kamera dan jendela berhasil ditutup.")



if __name__ == "__main__":
    main()
