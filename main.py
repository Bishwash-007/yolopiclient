import cv2
import websocket

ws = websocket.WebSocket()
ws.connect("ws://SERVER_IP:8000/ws/infer")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 640))
    _, encoded = cv2.imencode(".jpg", frame, [int(cv2.IMWRITE_JPEG_QUALITY), 75])

    ws.send(encoded.tobytes())
    detections = ws.recv()

    print(detections)