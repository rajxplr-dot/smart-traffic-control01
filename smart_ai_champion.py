import cv2
import numpy as np
import time
from collections import deque

cap = cv2.VideoCapture("traffic.mp4")

if not cap.isOpened():
    print("Video not found")
    exit()

fgbg = cv2.createBackgroundSubtractorMOG2(history=400, varThreshold=40)

# Countdown system
signal = "RED"
signal_timer = 5
last_switch = time.time()

# Density history for graph
density_history = deque(maxlen=100)

emergency_mode = False

while True:
    ret, frame = cap.read()
    if not ret:
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    frame = cv2.resize(frame, (1000, 600))
    roi = frame[250:600, 0:1000]

    mask = fgbg.apply(roi)
    kernel = np.ones((5,5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.medianBlur(mask, 5)

    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    vehicle_count = 0
    for cnt in contours:
        area = cv2.contourArea(cnt)
        if area > 2000:
            vehicle_count += 1
            x,y,w,h = cv2.boundingRect(cnt)
            cv2.rectangle(roi,(x,y),(x+w,y+h),(0,255,0),2)

    # Density %
    density = min(vehicle_count * 5, 100)
    density_history.append(density)

    current_time = time.time()

    # Emergency override
    if emergency_mode:
        signal = "GREEN"
        signal_timer = 10
    else:
        if current_time - last_switch >= signal_timer:
            if vehicle_count >= 15:
                signal = "GREEN"
                signal_timer = 15
            elif vehicle_count >= 7:
                signal = "YELLOW"
                signal_timer = 8
            else:
                signal = "RED"
                signal_timer = 5
            last_switch = current_time

    countdown = int(signal_timer - (current_time - last_switch))
    if countdown < 0:
        countdown = 0

    # UI HEADER
    overlay = frame.copy()
    cv2.rectangle(overlay, (0,0), (1000,130), (20,20,20), -1)
    cv2.addWeighted(overlay, 0.85, frame, 0.15, 0, frame)

    cv2.putText(frame,"SMART AI TRAFFIC CONTROL SYSTEM",
                (200,50), cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,255),2)

    cv2.putText(frame,f"Vehicle Count: {vehicle_count}",
                (200,95), cv2.FONT_HERSHEY_SIMPLEX,0.9,(255,255,255),2)

    cv2.putText(frame,f"Density: {density}%",
                (450,95), cv2.FONT_HERSHEY_SIMPLEX,0.9,(255,255,255),2)

    color = (0,255,0) if signal=="GREEN" else (0,255,255) if signal=="YELLOW" else (0,0,255)

    cv2.putText(frame,f"Signal: {signal}",
                (650,95), cv2.FONT_HERSHEY_SIMPLEX,1,color,3)

    cv2.putText(frame,f"Timer: {countdown}s",
                (850,95), cv2.FONT_HERSHEY_SIMPLEX,0.9,(255,255,255),2)

    cv2.line(frame,(0,250),(1000,250),(0,255,255),2)

    # Traffic Signal Panel
    panel = np.zeros((600,250,3), np.uint8)

    red = (0,0,255) if signal=="RED" else (60,60,60)
    yellow = (0,255,255) if signal=="YELLOW" else (60,60,60)
    green = (0,255,0) if signal=="GREEN" else (60,60,60)

    cv2.circle(panel,(125,150),45,red,-1)
    cv2.circle(panel,(125,300),45,yellow,-1)
    cv2.circle(panel,(125,450),45,green,-1)

    # Density Graph
    graph = np.zeros((150,1000,3), np.uint8)
    for i in range(1, len(density_history)):
        cv2.line(graph,
                 (i-1, 150-density_history[i-1]),
                 (i, 150-density_history[i]),
                 (0,255,0),2)

    cv2.imshow("Traffic Monitoring System", frame)
    cv2.imshow("Traffic Signal Panel", panel)
    cv2.imshow("Density Graph", graph)

    key = cv2.waitKey(30) & 0xFF

    # Press E to simulate emergency vehicle
    if key == ord('e'):
        emergency_mode = True
        last_switch = time.time()

    # Press N to disable emergency
    if key == ord('n'):
        emergency_mode = False

    if key == 27:
        break

cap.release()
cv2.destroyAllWindows()