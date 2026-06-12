import serial
import pyautogui
import time

# Replace COM6 with your Arduino's port
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

while True:
    data = arduino.readline().decode().strip()
    try:
        X, Y, Z = map(int, data.split(','))
        print(f"X={X}, Y={Y}, Z={Z}")  # Debug output

        # Adjust thresholds if needed
        if Y > 2000:          # Forward
            pyautogui.press('s')
        elif Y < -9500:       # Backward
            pyautogui.press('w')
        if X > 3750:          # Right
            pyautogui.press('d')
        elif X < -16000:       # Left
            pyautogui.press('a')
    except:
        pass

    # vjhddddddddwsaaaaaaasdddda