import cv2 
import mediapipe as mp
import gesture_detector
from canvas import Canvas

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles

def run_hand_motion_detector():
    cam = cv2.VideoCapture(index=0)
    width = int(cam.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cam.get(cv2.CAP_PROP_FRAME_HEIGHT))
    canvas = Canvas(width, height)
    with mp_hands.Hands(
        model_complexity=0,
        max_num_hands=2,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
    ) as hands:
        while cam.isOpened():
            success, frame=cam.read()
            frame = cv2.flip(frame, 1)
            if not success:
                print("Empty frame")
                continue
            frame_rgb=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(frame_rgb)
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    result = gesture_detector.detect_gesture(hand_landmarks)
                    index_tip = hand_landmarks.landmark[8]
                    x = int(index_tip.x * width)
                    y = int(index_tip.y * height)
                    print(gesture_detector.get_fingers_up(hand_landmarks))
                    print(result, x, y)
                    if result == "draw":
                        canvas.draw(x, y)
                    elif result == "move":
                        canvas.move(x, y)
                        canvas.prev_x = None
                        canvas.prev_y = None
                    elif result == "erase":
                        canvas.erase(x, y)
                        canvas.prev_x = None
                        canvas.prev_y = None
                    elif result == "change_color":
                        canvas.change_color((255,0,0))
                        canvas.prev_x = None
                        canvas.prev_y = None
                    elif result == "clear":
                        canvas.clear()
                        canvas.prev_x = None
                        canvas.prev_y = None           
                    else:
                        canvas.prev_x = None
                        canvas.prev_y = None                                    
                    mp_drawing.draw_landmarks(
                        image = frame,
                        landmark_list = hand_landmarks,
                        connections = mp_hands.HAND_CONNECTIONS,
                        landmark_drawing_spec = mp_drawing_styles.get_default_hand_landmarks_style(),
                        connection_drawing_spec = mp_drawing_styles.get_default_hand_connections_style(),
                    )
            mixed = cv2.addWeighted(frame, 0.7, canvas.canvas, 0.3, 0)
            cv2.imshow("Hand motion detector", mixed)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
        cam.release()
        cv2.destroyAllWindows()  
run_hand_motion_detector()