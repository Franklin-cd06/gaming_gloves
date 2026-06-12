import serial
import pyautogui
import time

# Replace COM6 with your Arduino's port
arduino = serial.Serial('COM3', 9600)
time.sleep(2)

while True:
    data = arduino.readline().decode().strip()
    try:
        ax, ay, az = map(int, data.split(','))
        print(f"AX={ax}, AY={ay}, AZ={az}")  # debug values

        # Adjust thresholds based on your glove tilt
        if ay > 10000:
            pyautogui.press('w')  # forward
        elif ay < -10000:
            pyautogui.press('s')  # backward
        elif ax > 10000:
            pyautogui.press('d')  # right
        elif ax < -10000:
            pyautogui.press('a')  # left

    except:
        pass

    