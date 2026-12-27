"""Use Python 3.11 on Windows. Press Q to stop."""
import subprocess
import time


def is_v_sign(points):
    # An upright hand has smaller y values at the top of the frame.
    return (points[8].y < points[6].y and points[12].y < points[10].y
            and points[16].y > points[14].y and points[20].y > points[18].y)


def main():
    import cv2
    import mediapipe as mp

    camera = cv2.VideoCapture(0)
    since = None
    launched = False
    try:
        with mp.solutions.hands.Hands(max_num_hands=1) as hands:
            while True:
                ok, frame = camera.read()
                if not ok:
                    raise RuntimeError("Check webcam access.")
                result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                detected = result.multi_hand_landmarks
                if detected and is_v_sign(detected[0].landmark):
                    if since is None:
                        since = time.monotonic()
                    if not launched and time.monotonic() - since >= 1.5:
                        subprocess.Popen(["calc.exe"])
                        launched = True
                else:
                    since = None
                cv2.imshow("Gesture launcher - Q to quit", frame)
                if cv2.waitKey(1) & 0xff == ord("q"):
                    break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
