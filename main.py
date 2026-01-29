import cv2
import websocket
import time
from picamera2 import Picamera2

SERVER_URL = "ws://SERVER_IP:8000/ws/infer"

ws = websocket.WebSocket()
ws.connect(SERVER_URL)

picam2 = Picamera2()
config = picam2.create_video_configuration(
    main={"size": (1280, 720), "format": "RGB888"}
)
picam2.configure(config)
picam2.start()

FPS_LIMIT = 8
FRAME_INTERVAL = 1.0 / FPS_LIMIT
last_time = 0

try:
    while True:
        frame = picam2.capture_array()

        now = time.time()
        if now - last_time < FRAME_INTERVAL:
            continue
        last_time = now

        frame = cv2.resize(frame, (640, 640))
        _, encoded = cv2.imencode(
            ".jpg",
            frame,
            [int(cv2.IMWRITE_JPEG_QUALITY), 75]
        )

        ws.send(encoded.tobytes())
        detections = ws.recv()

        print(detections)

finally:
    picam2.stop()
    ws.close()