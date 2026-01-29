import cv2
import websocket
import time

SERVER_URL = "ws://192.168.18.227:8000/ws/infer"

ws = websocket.WebSocket()
ws.connect(SERVER_URL)

pipeline = (
    "libcamerasrc ! "
    "video/x-raw,width=1280,height=720,framerate=30/1 ! "
    "videoconvert ! appsink"
)

cap = cv2.VideoCapture(pipeline, cv2.CAP_GSTREAMER)

if not cap.isOpened():
    raise RuntimeError("Camera not accessible")

FPS_LIMIT = 8
FRAME_INTERVAL = 1.0 / FPS_LIMIT
last_time = 0

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    now = time.time()
    if now - last_time < FRAME_INTERVAL:
        continue
    last_time = now

    frame = cv2.resize(frame, (640, 640))
    _, encoded = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 75])

    ws.send(encoded.tobytes())
    detections = ws.recv()

    print(detections)