import socket
import json
import time
import math

UDP_IP = "127.0.0.1"
UDP_PORT = 5005
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

print("Sending fake tracking coordinates... Press Ctrl+C to stop.")
t = 0
while True:
    # Simulate a person weaving side to side (X) and moving closer/further (Z)
    fake_x = 1.5 * math.sin(t)
    fake_y = 0.0  
    fake_z = 4.0 + 2.0 * math.cos(t * 0.5)

    data = {"x": fake_x, "y": fake_y, "z": fake_z}

    sock.sendto(json.dumps(data).encode(), (UDP_IP, UDP_PORT))
    print(f"Sent Mock Coordinates -> X: {fake_x:.2f}m, Y: {fake_y:.2f}m, Z: {fake_z:.2f}m")

    t += 0.1
    time.sleep(0.1)  # 10Hz matching real camera frame rates
